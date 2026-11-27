import { Routes, Route } from "react-router-dom";
import CatalogPage from "./pages/CatalogPage";
import ProductFormPage from "./pages/ProductFormPage";

function App() {
  return (
    <Routes>
      <Route path="/" element={<CatalogPage />} />
      <Route path="/products/new" element={<ProductFormPage />} />
      <Route path="/products/:id/edit" element={<ProductFormPage />} />
    </Routes>
  );
}

export default App;
