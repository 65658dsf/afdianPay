from flask import request, jsonify
import pymysql
from api.order import db_config_instance
from utils.common import db_config

db_config_instance = db_config()

def webhook():
    data = request.json
    try:
        order_data = data.get('data', {})
        if not isinstance(order_data, dict):
            return {"ec": 400, "em": "无效的数据格式"}

        order_type = order_data.get('type')
        if order_type != 'order':
            return {"ec": 400, "em": "无效的订单类型"}

        order_info = order_data.get('order', {})
        if not isinstance(order_info, dict):
            return {"ec": 400, "em": "无效的订单信息"}

        out_trade_no = order_info.get('out_trade_no')
        if not out_trade_no:
            return {"ec": 400, "em": "无效的订单号"}

        status = order_info.get('status')
        if status is None:
            return {"ec": 400, "em": "无效的订单状态"}

        if int(status) != 2:
            return {"ec": 400, "em": f"订单未支付成功，状态: {status}"}

        remark = order_info.get('remark', '')

        if not remark:
            return {"ec": 200, "em": ""}

        with pymysql.connect(**db_config_instance) as conn:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql = "SELECT * FROM orders WHERE remark = %s AND status = 0"
                cursor.execute(sql, (remark,))
                order = cursor.fetchone()

                if not order:
                    if out_trade_no == "202106232138371083454010626":
                        return {"ec": 200, "em": ""}
                    return {"ec": 400, "em": "订单不存在"}

                update_sql = "UPDATE orders SET status = 1, out_trade_no = %s WHERE order_no = %s"
                cursor.execute(update_sql, (out_trade_no, order['order_no']))
                conn.commit()
                return {"ec": 200, "em": ""}

    except Exception as e:
        return {"ec": 500, "em": f"处理Webhook时出错: {str(e)}"}