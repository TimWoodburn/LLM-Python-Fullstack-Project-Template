import { useState } from "react";

interface Props {
    onSubmit: (name: string, description: string) => void;
}

export const AddItemForm = ({ onSubmit }: Props) => {
    const [name, setName] = useState("");
    const [desc, setDesc] = useState("");

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        if (!name.trim() || !desc.trim()) return;
        onSubmit(name, desc);
        setName("");
        setDesc("");
    };

    return (
        <form onSubmit={handleSubmit}>
            <h2>Add New Item</h2>
            <div>
                <label htmlFor="item-name">Name:</label>
                <input id="item-name" value={name} onChange={(e) => setName(e.target.value)} required />
            </div>
            <div>
                <label htmlFor="item-desc">Description:</label>
                <input id="item-desc" value={desc} onChange={(e) => setDesc(e.target.value)} required />
            </div>
            <button type="submit">Submit</button>
        </form>
    );
};
