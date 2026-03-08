import type { Item } from "../api/items";

interface Props {
    items: Item[];
    onDelete: (id: string) => void;
}

export const ItemList = ({ items, onDelete }: Props) => {
    return (
        <div>
            <h2>Items</h2>
            {items.length === 0 && <p>No items found. Create one above!</p>}
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Description</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {items.map((item) => (
                        <tr key={item.id}>
                            <td>{item.id}</td>
                            <td>{item.name}</td>
                            <td>{item.description}</td>
                            <td>
                                <button onClick={() => onDelete(item.id)}>Delete</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};
