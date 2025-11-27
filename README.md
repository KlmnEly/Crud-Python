# Crud-Python

### Dependences
```
pip install Flask psycopg2-binary
pip install python-dotenv
```

### Database
```
CREATE TABLE products (
    id_product SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price NUMERIC(10, 2) NOT NULL
);
```