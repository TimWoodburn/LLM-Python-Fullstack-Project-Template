import { useEffect, useState, useCallback } from "react";
import type { Item } from "./api/items";
import { fetchHealth, fetchItems, createItem, deleteItem } from "./api/items";
import { AddItemForm } from "./components/AddItemForm";
import { ItemList } from "./components/ItemList";
import { StatusBanner } from "./components/StatusBanner";
import { logger } from "./logger";

function App() {
  const [items, setItems] = useState<Item[]>([]);
  const [isHealthy, setIsHealthy] = useState<boolean>(false);

  const checkHealth = useCallback(async () => {
    const health = await fetchHealth();
    setIsHealthy(health);
  }, []);

  const loadItems = useCallback(async () => {
    const data = await fetchItems();
    setItems(data);
  }, []);

  useEffect(() => {
    checkHealth();
    loadItems();
    const interval = setInterval(checkHealth, 5000);
    return () => clearInterval(interval);
  }, [checkHealth, loadItems]);

  const handleCreate = async (name: string, description: string) => {
    logger.info("creating_item", { name });
    const newItem = await createItem(name, description);
    if (newItem) {
      setItems((prev) => [...prev, newItem]);
    }
  };

  const handleDelete = async (id: string) => {
    logger.info("deleting_item", { id });
    const success = await deleteItem(id);
    if (success) {
      setItems((prev) => prev.filter((i) => i.id !== id));
    }
  };

  return (
    <div style={{ padding: "20px", fontFamily: "sans-serif" }}>
      <h1>LLM-Python-Fullstack Demo</h1>
      <StatusBanner isHealthy={isHealthy} />
      <AddItemForm onSubmit={handleCreate} />
      <hr />
      <ItemList items={items} onDelete={handleDelete} />
    </div>
  );
}

export default App;
