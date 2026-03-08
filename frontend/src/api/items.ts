import { logger } from "../logger";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "";
// Ensure path starts with /
const getUrl = (path: string) => `${API_BASE}${path.startsWith('/') ? path : '/' + path}`;

export interface Item {
    id: string;
    name: string;
    description: string;
}

export const fetchHealth = async (): Promise<boolean> => {
    try {
        const res = await fetch(getUrl("/health"));
        logger.info("api_fetch_health_response", { status: res.status, ok: res.ok });
        return res.ok;
    } catch (e) {
        logger.error("api_fetch_health_failed", { error: String(e) });
        return false;
    }
};

export const fetchItems = async (): Promise<Item[]> => {
    try {
        const res = await fetch(getUrl("/api/v1/items"));
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        return data.items || [];
    } catch (e) {
        logger.error("api_fetch_items_failed", { error: String(e) });
        return [];
    }
};

export const createItem = async (name: string, description: string): Promise<Item | null> => {
    try {
        const res = await fetch(getUrl("/api/v1/items"), {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ name, description }),
        });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return await res.json();
    } catch (e) {
        logger.error("api_create_item_failed", { error: String(e) });
        return null;
    }
};

export const deleteItem = async (id: string): Promise<boolean> => {
    try {
        const res = await fetch(getUrl(`/api/v1/items/${id}`), {
            method: "DELETE",
        });
        return res.ok;
    } catch (e) {
        logger.error("api_delete_item_failed", { error: String(e) });
        return false;
    }
};
