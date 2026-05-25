CREATE TABLE fact_sales (
    sale_id SERIAL PRIMARY KEY,
    order_id INT,
    customer_id INT,
    product_id INT,
    quantity INT,
    subtotal DECIMAL(10,2),
    total_amount DECIMAL(10,2),
    order_date DATE
);
 