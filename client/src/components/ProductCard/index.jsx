import { Link } from "react-router-dom";

export function ProductCard({ product, onDelete }) {
  const categoryName = product?.category?.name;

  const handleDelete = async () => {
    const confirmed = window.confirm(`Delete product "${product?.name}"?`);
    if (!confirmed) {
      return;
    }
    try {
      await onDelete(product.id);
    } catch (error) {
      // Errors are surfaced by the parent through the error state.
      throw error;
    }
  };

  return (
    <div className="card">
      {product?.image ? <img src={product.image} alt={product.name} /> : null}
      <h3>{product?.name}</h3>
      <p className="price">{product?.price}</p>
      <p className="category">{categoryName}</p>
      <div>
        <Link className="btn" to={`/products/${product?.id}/edit`}>
          Edit
        </Link>{" "}
        <button className="btn btn-danger" onClick={handleDelete}>
          Delete
        </button>
      </div>
    </div>
  );
}
