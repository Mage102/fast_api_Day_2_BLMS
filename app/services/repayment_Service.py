from app.repositories.repayment_repo import RepaymentRepository
from app.repositories.application_repo import ApplicationRepository
from app.exceptions.custom_exceptions import AppException


class RepaymentService:

    # ✅ Add repayment
    def add_repayment(self, db, data):
        repo = RepaymentRepository()
        app_repo = ApplicationRepository()

        application = app_repo.get_by_id(db, data.loan_application_id)

        if not application:
            raise AppException("Loan application not found")

        if application.status not in ["approved", "disbursed"]:
            raise AppException("Loan is not active")

        repayment = repo.create(db, {
            "loan_application_id": data.loan_application_id,
            "amount_paid": data.amount_paid,
            "payment_status": "completed"
        })

        # 🔥 total paid calculation
        total_paid = repo.get_total_paid(db, data.loan_application_id)

        # 🔥 close loan if fully paid
        if application.approved_amount and total_paid >= application.approved_amount:
            app_repo.update_status(db, application, "closed")

        return repayment

    # ✅ Get repayment history
    def get_repayments(self, db, application_id):
        repayments = RepaymentRepository().get_by_application(db, application_id)

        return repayments