import pymysql
from flask import request, jsonify

from utils.common import db_config, generate_afdian_link, generate_order_no

db_config_instance = db_config()

def create_order():
    try:
        data = request.get_json()
        product_id = data['product_id']
    except:
        return jsonify({"code": 400, "msg": "请求异常"})
    try:
        order_no = generate_order_no()
        with pymysql.connect(**db_config_instance) as conn:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql = "INSERT INTO orders (order_no, product_id) VALUES (%s, %s)"
                cursor.execute(sql, (order_no, product_id))
                conn.commit()
        afdian_link = generate_afdian_link(order_no, product_id)
        return jsonify({"code": 200, "msg": "创建成功", "order_no": order_no, "afdian_link": afdian_link})
    except Exception as e:
        print(e)
        return jsonify({"code": 500, "msg": "创建失败"})


def query_order():
    try:
        data = request.get_json()

        order_no = data['order_no']
    except:
        return jsonify({"code": 400, "msg": "请求异常"})
    try:
        with pymysql.connect(**db_config_instance) as conn:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql = "SELECT * FROM orders WHERE order_no = %s"
                cursor.execute(sql, (order_no,))
                order = cursor.fetchone()
                if order['status'] == 1:
                    return jsonify({"code": 200, "msg": "订单已支付"})
                elif order['status'] == 0:
                    return jsonify({"code": 400, "msg": "订单未支付"})
                else:
                    return jsonify({"code": 400, "msg": "订单不存在"})

    except Exception as e:
        print(e)
        return jsonify({"code": 500, "msg": "查询失败"})


