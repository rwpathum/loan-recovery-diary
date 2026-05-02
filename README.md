
from flask import Flask, render_template, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "lrd-solo-2024")
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///lrd_solo.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
PIN = os.environ.get("APP_PIN", "1234")

class Loan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    loan_no = db.Column(db.String(50), unique=True, nullable=False)
    loan_type = db.Column(db.String(100))
    granted_amount = db.Column(db.Float)
    date_of_grant = db.Column(db.String(30))
    interest_rate = db.Column(db.Float)
    num_installments = db.Column(db.Integer)
    monthly_installment = db.Column(db.Float)
    loan_status = db.Column(db.String(50))
    capital_outstanding = db.Column(db.Float)
    arrears = db.Column(db.Float)
    borrower_name = db.Column(db.String(150))
    nic = db.Column(db.String(50))
    address1 = db.Column(db.String(200))
    address2 = db.Column(db.String(200))
    city = db.Column(db.String(100))
    district = db.Column(db.String(100))
    mobile = db.Column(db.String(30))
    home_phone = db.Column(db.String(30))
    email = db.Column(db.String(150))
    occupation = db.Column(db.String(100))
    cob_name = db.Column(db.String(150))
    cob_relationship = db.Column(db.String(100))
    cob_address1 = db.Column(db.String(200))
    cob_address2 = db.Column(db.String(200))
    cob_city = db.Column(db.String(100))
    cob_district = db.Column(db.String(100))
    cob_mobile = db.Column(db.String(30))
    cob_home = db.Column(db.String(30))
    cob_nic = db.Column(db.String(50))
    cob_occupation = db.Column(db.String(100))
    security_type = db.Column(db.String(100))
    security_desc = db.Column(db.Text)
    g1_name = db.Column(db.String(150))
    g1_relationship = db.Column(db.String(100))
    g1_address1 = db.Column(db.String(200))
    g1_address2 = db.Column(db.String(200))
    g1_city = db.Column(db.String(100))
    g1_district = db.Column(db.String(100))
    g1_mobile = db.Column(db.String(30))
    g1_home = db.Column(db.String(30))
    g1_nic = db.Column(db.String(50))
    g1_occupation = db.Column(db.String(100))
    g2_name = db.Column(db.String(150))
    g2_relationship = db.Column(db.String(100))
    g2_address1 = db.Column(db.String(200))
    g2_address2 = db.Column(db.String(200))
    g2_city = db.Column(db.String(100))
    g2_district = db.Column(db.String(100))
    g2_mobile = db.Column(db.String(30))
    g2_home = db.Column(db.String(30))
    g2_nic = db.Column(db.String(50))
    g2_occupation = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

class RecoveryAction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    loan_no = db.Column(db.String(50), nullable=False)
    saved_at = db.Column(db.DateTime, default=datetime.utcnow)
    action_taken = db.Column(db.Text)
    action_date = db.Column(db.String(30))
    next_action = db.Column(db.Text)
    next_action_date = db.Column(db.String(30))
    legal_stage = db.Column(db.String(200))
    last_pay_date = db.Column(db.String(30))
    last_pay_amount = db.Column(db.Float)
    remarks = db.Column(db.Text)

def auth_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("unlocked"):
            return jsonify({"error": "Locked"}), 401
        return f(*args, **kwargs)
    return decorated

@app.route("/")
def index():
    return render_template("app.html")

@app.route("/api/unlock", methods=["POST"])
def unlock():
    data = request.json
    if data.get("pin") == PIN:
        session["unlocked"] = True
        return jsonify({"success": True})
    return jsonify({"error": "Wrong PIN"}), 401

@app.route("/api/lock", methods=["POST"])
def lock():
    session.clear()
    return jsonify({"success": True})

@app.route("/api/status")
def status():
    return jsonify({"unlocked": bool(session.get("unlocked"))})

@app.route("/api/stats")
@auth_required
def stats():
    total = Loan.query.count()
    overdue = Loan.query.filter(Loan.loan_status.ilike("%over%")).count()
    actions = RecoveryAction.query.count()
    arrears = db.session.query(db.func.sum(Loan.arrears)).scalar() or 0
    return jsonify({"total_loans": total, "overdue": overdue, "total_actions": actions, "total_arrears": round(arrears, 2)})

@app.route("/api/loans", methods=["GET"])
@auth_required
def get_loans():
    loans = Loan.query.order_by(Loan.id.desc()).all()
    return jsonify([{c.name: getattr(l, c.name) for c in l.__table__.columns} for l in loans])

@app.route("/api/loans/<ln>", methods=["GET"])
@auth_required
def get_loan(ln):
    l = Loan.query.filter_by(loan_no=ln).first()
    if not l: return jsonify({"error": "Not found"}), 404
    return jsonify({c.name: getattr(l, c.name) for c in l.__table__.columns})

@app.route("/api/loans", methods=["POST"])
@auth_required
def add_loan():
    d = request.json
    if Loan.query.filter_by(loan_no=d.get("loan_no")).first():
        return jsonify({"error": "Loan No. already exists"}), 409
    l = Loan(**{k: v for k, v in d.items() if hasattr(Loan, k)})
    db.session.add(l); db.session.commit()
    return jsonify({"success": True})

@app.route("/api/loans/<ln>", methods=["PUT"])
@auth_required
def update_loan(ln):
    l = Loan.query.filter_by(loan_no=ln).first()
    if not l: return jsonify({"error": "Not found"}), 404
    for k, v in request.json.items():
        if hasattr(l, k): setattr(l, k, v)
    l.updated_at = datetime.utcnow()
    db.session.commit()
    return jsonify({"success": True})

@app.route("/api/loans/<ln>", methods=["DELETE"])
@auth_required
def delete_loan(ln):
    l = Loan.query.filter_by(loan_no=ln).first()
    if not l: return jsonify({"error": "Not found"}), 404
    RecoveryAction.query.filter_by(loan_no=ln).delete()
    db.session.delete(l); db.session.commit()
    return jsonify({"success": True})

@app.route("/api/actions", methods=["GET"])
@auth_required
def get_all_actions():
    actions = RecoveryAction.query.order_by(RecoveryAction.saved_at.desc()).all()
    return jsonify([action_dict(a) for a in actions])

@app.route("/api/actions/<ln>", methods=["GET"])
@auth_required
def get_actions(ln):
    actions = RecoveryAction.query.filter_by(loan_no=ln).order_by(RecoveryAction.saved_at.desc()).all()
    return jsonify([action_dict(a) for a in actions])

@app.route("/api/actions", methods=["POST"])
@auth_required
def add_action():
    d = request.json
    a = RecoveryAction(
        loan_no=d.get("loan_no"), action_taken=d.get("action_taken"),
        action_date=d.get("action_date"), next_action=d.get("next_action"),
        next_action_date=d.get("next_action_date"), legal_stage=d.get("legal_stage"),
        last_pay_date=d.get("last_pay_date"),
        last_pay_amount=float(d["last_pay_amount"]) if d.get("last_pay_amount") else None,
        remarks=d.get("remarks")
    )
    db.session.add(a); db.session.commit()
    return jsonify({"success": True})

def action_dict(a):
    return {
        "id": a.id, "loan_no": a.loan_no,
        "saved_at": a.saved_at.strftime("%d-%b-%Y %H:%M") if a.saved_at else "",
        "action_taken": a.action_taken, "action_date": a.action_date,
        "next_action": a.next_action, "next_action_date": a.next_action_date,
        "legal_stage": a.legal_stage, "last_pay_date": a.last_pay_date,
        "last_pay_amount": a.last_pay_amount, "remarks": a.remarks
    }

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=False)
