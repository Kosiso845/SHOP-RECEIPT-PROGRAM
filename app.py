
from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

VAT_RATE = 0.075


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        shop_name = request.form.get("shop_name", "").strip()
        customer_name = request.form.get("customer_name", "").strip()

        item_names = request.form.getlist("item_name")
        prices = request.form.getlist("price")
        quantities = request.form.getlist("quantity")

        discount_percent = request.form.get("discount_percent", "0")
        amount_paid = request.form.get("amount_paid", "0")

        items = []
        subtotal = 0

        try:

            discount_percent = float(discount_percent)
            amount_paid = float(amount_paid)

            for i in range(len(item_names)):

                name = item_names[i].strip()
                price = float(prices[i])
                quantity = int(quantities[i])

                if name == "":
                    continue

                if price < 0 or quantity < 1:
                    return render_template(
                        "index.html",
                        error="Please enter valid item details."
                    )

                item_total = round(price * quantity, 2)

                subtotal += item_total

                items.append({
                    "name": name,
                    "price": price,
                    "quantity": quantity,
                    "total": item_total
                })

        except (ValueError, IndexError):
            return render_template(
                "index.html",
                error="Please enter valid numbers and item details."
            )

        if not shop_name or not customer_name:
            return render_template(
                "index.html",
                error="Please enter shop and customer names."
            )

        if not items:
            return render_template(
                "index.html",
                error="Please add at least one item."
            )

        if discount_percent < 0 or discount_percent > 100:
            return render_template(
                "index.html",
                error="Discount must be between 0 and 100."
            )

        if amount_paid < 0:
            return render_template(
                "index.html",
                error="Amount paid cannot be negative."
            )

        subtotal = round(subtotal, 2)

        discount_amount = round(
            subtotal * discount_percent / 100, 2
        )

        amount_after_discount = round(
            subtotal - discount_amount, 2
        )

        vat_amount = round(
            amount_after_discount * VAT_RATE, 2
        )

        grand_total = round(
            amount_after_discount + vat_amount, 2
        )

        change = round(
            max(amount_paid - grand_total, 0), 2
        )

        balance_due = round(
            max(grand_total - amount_paid, 0), 2
        )

        date_time = datetime.now().strftime(
            "%d-%m-%Y %I:%M %p"
        )

        return render_template(
            "index.html",
            shop_name=shop_name,
            customer_name=customer_name,
            items=items,
            subtotal=subtotal,
            discount_percent=discount_percent,
            discount_amount=discount_amount,
            vat_amount=vat_amount,
            grand_total=grand_total,
            amount_paid=amount_paid,
            change=change,
            balance_due=balance_due,
            date_time=date_time
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
