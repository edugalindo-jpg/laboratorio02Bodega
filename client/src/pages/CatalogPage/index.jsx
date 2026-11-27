import { useEffect, useState } from "react";

import { categoryService } from "../../services/categoryService";
import { productService } from "../../services/productService";
import { CategoryFilter } from "../../components/CategoryFilter";
import { Loading } from "../../components/Loading";
import { ErrorMessage } from "../../components/ErrorMessage";
import { ProductCard } from "../../components/ProductCard";

export default function CatalogPage() {
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [categoryId, setCategoryId] = useState(null);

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
    const loadProducts = async () => {
      setLoading(true);
      setError(null);
      try {
        const data = await productService.list(categoryId);
        setProducts(data);
      } catch (err) {
        setError(err);
      } finally {
        setLoading(false);
      }
    };
    loadProducts();
  }, [categoryId]);

  const handleDelete = async (id) => {
    await productService.remove(id);
    const data = await productService.list(categoryId);
    setProducts(data);
  };

  if (loading) {
    return <Loading />;
  }

  if (error) {
    return <ErrorMessage message="Unable to load the product catalog." />;
  }

  return (
    <div className="container">
      <h1>Store Catalog</h1>
      <CategoryFilter categories={categories} selectedId={categoryId} onChange={setCategoryId} />
      {products.length === 0 ? (
        <p className="empty">No products found.</p>
      ) : (
        <div className="card-grid">
          {products.map((product) => (
            <ProductCard key={product.id} product={product} onDelete={handleDelete} />
          ))}
        </div>
      )}
    </div>
  );
}
