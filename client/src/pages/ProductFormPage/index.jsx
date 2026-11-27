import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import { categoryService } from "../../services/categoryService";
import { productService } from "../../services/productService";

export default function ProductFormPage() {
  const { id } = useParams();
  const navigate = useNavigate();

  const isEdit = Boolean(id);

  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [price, setPrice] = useState("");
  const [stock, setStock] = useState("");
  const [image, setImage] = useState(null);
  const [categoryId, setCategoryId] = useState("");
  const [categories, setCategories] = useState(null);
  const [loading, setLoading] = useState(isEdit);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    const loadCategories = async () => {
      try {
        const data = await categoryService.list();
        setCategories(data);
      } catch (err) {
        setError(err);
      }
    };
    loadCategories();
  }, []);

  useEffect(() => {
    if (!isEdit) {
      return;
    }
    const loadProduct = async () => {
      try {
        const data = await productService.getById(Number(id));
        setName(data.name);
        setDescription(data.description || "");
        setPrice(String(data.price ?? ""));
        setStock(String(data.stock ?? ""));
        setCategoryId(data.category ? String(data.category.id) : "");
        if (data.image) {
          setImage({ ...data });
        }
      } catch (err) {
        setError(err);
      } finally {
        setLoading(false);
      }
    };
    loadProduct();
  }, [id, isEdit]);

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSaving(true);
    setError(null);
    try {
      const payload = {
        name,
        description,
        price: Number(price),
        stock: Number(stock),
        categoryId: Number(categoryId),
      };
      if (image instanceof File) {
        payload.image = image;
      }
      if (isEdit) {
        await productService.update(Number(id), payload);
      } else {
        await productService.create(payload);
      }
      navigate("/");
    } catch (err) {
      setError(err);
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return <p>Loading product...</p>;
  }

  return (
    <div className="container">
      <h1>{isEdit ? "Edit Product" : "New Product"}</h1>
      {error ? <div className="error">Unable to save the product.</div> : null}
      <form onSubmit={handleSubmit}>
        <div>
          <label>
            Name:
            <input value={name} onChange={(e) => setName(e.target.value)} required />
          </label>
        </div>
        <div>
          <label>
            Description:
            <input value={description} onChange={(e) => setDescription(e.target.value)} />
          </label>
        </div>
        <div>
          <label>
            Price:
            <input type="number" step="0.01" value={price} onChange={(e) => setPrice(e.target.value)} required />
          </label>
        </div>
        <div>
          <label>
            Stock:
            <input type="number" value={stock} onChange={(e) => setStock(e.target.value)} required />
          </label>
        </div>
        <div>
          <label>
            Image:
            <input type="file" onChange={(e) => setImage(e.target.files?.[0] ?? null)} />
          </label>
        </div>
        <div>
          <label>
            Category:
            <select value={categoryId || ""} onChange={(e) => setCategoryId(e.target.value)}>
              <option value="">Select a category</option>
              {(categories || []).map((category) => (
                <option key={category.id} value={category.id}>
                  {category.name}
                </option>
              ))}
            </select>
          </label>
        </div>
        <button className="btn btn-primary" type="submit" disabled={saving}>
          {saving ? "Saving..." : isEdit ? "Update Product" : "Create Product"}
        </button>
      </form>
    </div>
  );
}
