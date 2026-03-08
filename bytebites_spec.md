# ByteBites Spec

## Client Feature Request
We need to build the backend logic for the ByteBites app.
The system needs to manage our customers, tracking their names
and their past purchase history so the system can verify they are real users.

These customers need to browse specific food items (like a "Spicy Burger" 
or "Large Soda"), so we must track the name, price, category, and popularity 
rating for every item we sell.

We also need a way to manage the full collection of items — a digital list 
that holds all items and lets us filter by category such as "Drinks" or "Desserts".

Finally, when a user picks items, we need to group them into a single transaction. 
This transaction object should store the selected items and compute the total cost.

## Candidate Classes
1. Customer — stores name and purchase history
2. MenuItem — stores name, price, category, popularity rating
3. Menu — holds all MenuItems, can filter by category
4. Order — holds selected items, computes total cost

┌─────────────────────────────┐
│          Customer           │
├─────────────────────────────┤
│ - name: str                 │
│ - purchase_history: list    │
├─────────────────────────────┤
│ + verify_user(): bool       │
│ + get_purchase_history():   │
│     list                    │
└─────────────────────────────┘
           │
           │ places
           ▼
┌─────────────────────────────┐       ┌─────────────────────────────┐
│            Order            │       │           Menu              │
├─────────────────────────────┤       ├─────────────────────────────┤
│ - items: list[MenuItem]     │       │ - items: list[MenuItem]     │
├─────────────────────────────┤       ├─────────────────────────────┤
│ + add_item(item: MenuItem)  │       │ + add_item(item: MenuItem)  │
│ + compute_total(): float    │       │ + filter_by_category(       │
│ + get_items(): list         │       │     category: str): list    │
└─────────────────────────────┘       │ + get_all_items(): list     │
           │                          └─────────────────────────────┘
           │ contains                            │
           └──────────────┬──────────────────────┘
                          │ contains
                          ▼
           ┌─────────────────────────────┐
           │          MenuItem           │
           ├─────────────────────────────┤
           │ - name: str                 │
           │ - price: float              │
           │ - category: str             │
           │ - popularity_rating: float  │
           ├─────────────────────────────┤
           │ + get_details(): dict       │
           └─────────────────────────────┘