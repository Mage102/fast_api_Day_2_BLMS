from app.repositories.product_repo import ProductRepository
from app.exceptions.custom_exceptions import AppException


class ProductService:

    def create(self, db, product):
        return ProductRepository().create(db, product.dict())

    def get_all(self, db, skip: int = 0, limit: int = 10):
        return ProductRepository().get_all(db, skip, limit)

    def get_by_id(self, db, product_id: int):
        product = ProductRepository().get_by_id(db, product_id)

        if not product:
            raise AppException("Loan product not found")

        return product

    def update(self, db, product_id: int, data):
        repo = ProductRepository()
        product = repo.get_by_id(db, product_id)

        if not product:
            raise AppException("Loan product not found")

        for key, value in data.dict().items():
            setattr(product, key, value)

        db.commit()
        db.refresh(product)
        return product

    def delete(self, db, product_id: int):
        repo = ProductRepository()
        product = repo.get_by_id(db, product_id)

        if not product:
            raise AppException("Loan product not found")

        db.delete(product)
        db.commit()
        return {"message": "Deleted successfully"}