export function CategoryFilter({ categories, selectedId, onChange }) {
  if (!categories) {
    return null;
  }

  return (
    <div>
      <label>
        Category:{" "}
        <select
          value={selectedId || ""}
          onChange={(event) => onChange(event.target.value ? Number(event.target.value) : null)}
        >
          <option value="">All</option>
          {(categories || []).map((category) => (
            <option key={category.id} value={category.id}>
              {category.name}
            </option>
          ))}
        </select>
      </label>
    </div>
  );
}
