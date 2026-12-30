
CREATE TABLE inventory_inventoryitem (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL
        CHECK (length(trim(name)) > 0),
    quantity INTEGER NOT NULL
        CHECK (quantity > 0),
    created_at DATETIME NOT NULL
        DEFAULT CURRENT_TIMESTAMP
);


INSERT INTO inventory_inventoryitem (name, quantity)
VALUES (?, ?);