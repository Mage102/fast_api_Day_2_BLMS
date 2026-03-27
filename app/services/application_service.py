from app.repositories.application_repo import ApplicationRepository
from app.repositories.product_repo import ProductRepository
from app.exceptions.custom_exceptions import AppException


class ApplicationService:

    # ✅ Customer applies
    def apply_loan(self, db, data):
        product = ProductRepository().get_by_id(db, data.product_id)

        if not product:
            raise AppException("Loan product not found")

        if data.requested_amount > product.max_amount:
            raise AppException("Requested amount exceeds product limit")

        return ApplicationRepository().create(db, data.dict())

    # ✅ Get one application
    def get_application(self, db, application_id):
        application = ApplicationRepository().get_by_id(db, application_id)

        if not application:
            raise AppException("Application not found")

        return application

    # ✅ List applications (pagination)
    def list_applications(self, db, skip=0, limit=10):
        return ApplicationRepository().get_all(db, skip, limit)

    # ✅ Approve / Reject
    def update_status(self, db, application_id, status, officer_id, approved_amount=None):
        repo = ApplicationRepository()
        application = repo.get_by_id(db, application_id)

        if not application:
            raise AppException("Application not found")

        if application.status != "pending":
            raise AppException("Only pending applications can be updated")

        if status == "approved":
            if approved_amount is None:
                raise AppException("Approved amount required")

        return repo.update_status(
            db,
            application,
            status=status,
            approved_amount=approved_amount,
            processed_by=officer_id
        )