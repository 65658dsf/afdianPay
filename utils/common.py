import random
import string
import time
import json
import pymysql
from urllib.parse import urlencode

def db_config():
    with open("db_config.json", "r") as file:
        config = json.load(file)
    return config


def generate_order_no():
    timestamp = str(int(time.time()))
    remaining_length = 32 - len("SFP" + timestamp)
    random_digits = "".join(random.choices(string.digits, k=remaining_length))
    order_no = f"SFP{timestamp}{random_digits}"
    return order_no


def generate_afdian_link(order_no, product_id):
    with pymysql.connect(**db_config()) as conn:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            sql = "SELECT * FROM products WHERE id = %s"
            cursor.execute(sql, (product_id,))
            product = cursor.fetchone()
    if not product:
        raise ValueError(f"Product with ID {product_id} not found.")
    params = {
        "product_type": "1",
        "plan_id": product['plan_id'],
        "remark": order_no,
        "sku": json.dumps([{"sku_id": product['sku_id'], "count": 1}]),
        "viokrz_ex": "0",
    }
    afdian_link = f"https://ifdian.net/order/create?params={urlencode(params)}"
    return afdian_link
