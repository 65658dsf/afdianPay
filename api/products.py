import pymysql
from flask import request, jsonify
from api.order import db_config_instance
from utils.common import db_config

db_config_instance = db_config()

def create_product():
    try:
        data = request.get_json()
        product_name = data['product_name']
        product_price = data['product_price']
        plain_id = data["plain_id"]
        sku_id = data["sku_id"]
        with pymysql.connect(**db_config_instance) as conn:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql = "INSERT INTO products (product_name, product_price, plain_id, sku_id) VALUES (%s, %s, %s, %s)"
                cursor.execute(sql, (product_name, product_price, plain_id, sku_id))
                conn.commit()
        return jsonify({"code": 200, "msg": "创建成功"})
    except:
        return jsonify({"code": 400, "msg": "请求异常"})

def delete_product():
    try:
        data = request.get_json()
        product_id = data['product_id']
        with pymysql.connect(**db_config_instance) as conn:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql = "DELETE FROM products WHERE product_id = %s"
                cursor.execute(sql, (product_id,))
                conn.commit()
        return jsonify({"code": 200, "msg": "删除成功"})
    except:
        return jsonify({"code": 400, "msg": "请求异常"})

def update_product():
    try:
        data = request.get_json()
        product_id = data['product_id']
        product_name = data['product_name']
        product_price = data['product_price']
        plain_id = data["plain_id"]
        sku_id = data["sku_id"]
        with pymysql.connect(**db_config_instance) as conn:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql = "UPDATE products SET product_name = %s, product_price = %s, plain_id = %s, sku_id = %s WHERE product_id = %s"
                cursor.execute(sql, (product_name, product_price, plain_id, sku_id, product_id))
                conn.commit()
        return jsonify({"code": 200, "msg": "更新成功"})
    except:
        return jsonify({"code": 400, "msg": "请求异常"})
    
def get_products():
    try:
        with pymysql.connect(**db_config_instance) as conn:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql = "SELECT id, name, description FROM products"
                cursor.execute(sql)
                products = cursor.fetchall()
        return jsonify({"code": 200, "msg": "获取成功", "data": products})
    except Exception as e:
        print(e)
        return jsonify({"code": 400, "msg": "请求异常"})
