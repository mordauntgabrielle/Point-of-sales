from fastapi import FastAPI
from database import Base, engine

from routers.products_router import router as product_router
from routers.users_router import router as user_router
from routers.customers_routers import router as customer_router
from routers.categories_routers import router as category_router
from routers.suppliers_router import router as supplier_router
from routers.sales_router import router as sale_router
from routers.sale_items_router import router as sale_item_router
from routers.payments_routers import router as payment_router
from routers.receipts_router import router as receipt_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="pos Api")

app.include_router(product_router)
app.include_router(user_router)
app.include_router(customer_router)
app.include_router(category_router)
app.include_router(supplier_router)
app.include_router(sale_router)
app.include_router(sale_item_router)
app.include_router(payment_router)
app.include_router(receipt_router)

@app.get("/")
def read_root():
    return {"status": "success", "message": "POS System Backend API is active"}