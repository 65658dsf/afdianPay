from flask import Flask
from flask_cors import CORS
from api.order import create_order,query_order
from api.webhook import webhook
from api.products import create_product,delete_product,update_product,get_products


app = Flask(__name__)
CORS(app)

app.add_url_rule("/order/create", view_func=create_order, methods=["POST"])
app.add_url_rule("/order/query", view_func=query_order, methods=["POST"])
app.add_url_rule("/afdian/webhook", view_func=webhook, methods=["POST"])
app.add_url_rule("/product/create", view_func=create_product, methods=["POST"])
app.add_url_rule("/product/delete", view_func=delete_product, methods=["POST"])
app.add_url_rule("/product/update", view_func=update_product, methods=["POST"])
app.add_url_rule("/product/get", view_func=get_products, methods=["GET"])


if __name__ == '__main__':
    app.run(debug=True, threaded=True)

