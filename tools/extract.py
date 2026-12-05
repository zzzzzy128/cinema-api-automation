import logging

import jsonpath

from tools.send_request import send_sql_request
import allure


def json_extract(case,all,res):
    if case["jsonExData"]:
        for key, value in eval(case["jsonExData"]).items():
            value = jsonpath.jsonpath(res.json(), value)[0]
            # print(key)
            # print(value)
            all[key] = value
            # print(all)
        logging.info(f"4.JSON提取，根据{value}提取数据，此时全局变量为：{all}")
        # 添加allure附件
        allure.attach(
            f"JSON提取后全局变量：{all}",
            name="JSON提取结果",
            attachment_type=allure.attachment_type.TEXT
        )


def sql_extract(case,all):
    if case["sqlExData"]:
        for key, value in eval(case["sqlExData"]).items():
            # print(key)
            # print(value)
            # conn = pymysql.connect(
            #     host="127.0.0.1",
            #     port=3306,
            #     database="movie",
            #     user="root",
            #     password="123456",
            #     charset="utf8"
            #  )
            # cur = conn.cursor()
            # cur.execute(value)
            # result = cur.fetchone()
            # cur.close()
            # conn.close()
            value = send_sql_request(value)
            # print(value)
            all[key] = value
            # print(all)
        logging.info(f"sql提取，根据{case['sqlExData']}提取数据，此时全局变量为：{all}")
        # 添加allure附件
        allure.attach(
            f"SQL提取后全局变量：{all}",
            name="SQL提取结果",
            attachment_type=allure.attachment_type.TEXT
        )
