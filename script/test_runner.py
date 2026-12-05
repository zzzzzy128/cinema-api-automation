import logging

from jinja2 import Template
import pytest
from tools.allure_tools import allure_init
from tools.analyse_case import analyse_case
from tools.asserts import http_assert, sql_assert
from tools.excel_tools import read_excel
from tools.extract import json_extract, sql_extract
from tools.send_request import send_http_request


#创建session会话，保存cookie
# session = requests.Session()
class TestRunner:
    # 读测试数据
    data = read_excel()

    # 提取后的数据需要初始化一个全局的属性来保存，可以使用 {} 空字典
    all = {}

    @pytest.mark.parametrize("case", data)
    def test_case(self, case):
        # print(case)
        #引用全局变量all
        all=self.all
        # 根据all的值，渲染case
        case = eval(Template(str(case)).render(self.all))
        #初始化allure报告
        allure_init(case)

        # 0. 测试用例的描述信息日志
        logging.info(f"0.用例ID:{case['id']} 模块:{case['feature']} 场景:{case['story']} 标题:{case['title']}")
        # 单独渲染jsonExData里的占位符
        # if case.get("jsonExData"):
        #     case["jsonExData"] = Template(str(case["jsonExData"])).render(self.all)
        #     print("渲染后的jsonExData：", case["jsonExData"])

        # 1.数据解析：
        request_data=analyse_case(case)
        #2.发起请求，得到响应结果
        res=send_http_request(**request_data)
        # print(res.json())
        # 核心步骤3：处理断言
        # http断言
        http_assert(case, res)
        # if case["check"]:
        #     assert jsonpath.jsonpath(res.json(), case["check"])[0] == case["expected"]
        # else:
        #     assert case["expected"] in res.text

        #数据库断言
        # print("sql_check的值：", case["sql_check"])
        # print("sql_expected的值：", case["sql_expected"])
        sql_assert(case)
        # if case["sql_check"] and case["sql_expected"]:
        #     assert send_sql_request(case["sql_check"])==case["sql_expected"]

#                 conn = pymysql.Connect(
            #     host="127.0.0.1",
            #     port=3306,
            #     database="movie",
            #     user="root",
            #     password="123456",
            #     charset="utf8"
            # )
            # cur = conn.cursor()
            # cur.execute(case["sql_check"])
            # result = cur.fetchone()
            # cur.close()
            # conn.close()
            # assert result[0] == case["sql_expected"]

        # 核心步骤4：提取
        # JSON提取
        json_extract(case, all, res)

        # if case["jsonExData"]:
            # 首先要把 jsonExData 的 key，value 拆开
            # for key, value in eval(case["jsonExData"]).items():
            #     value = jsonpath.jsonpath(res.json(), value)[0]
            #     print(key)
            #     print(value)
            #     all[key] = value
            #     print(all)


            # 数据库提取
        sql_extract(case,all)
        # if case["sqlExData"]:
        #     for key, value in eval(case["sqlExData"]).items():
        # #         # print(key)
        # #         # print(value)
        #         value = send_sql_request(value)
        # #         # print(value)
        #         all[key] = value
        # #         # print(all)

        # if case["sql_check"] and case["sql_expected"]:
        #     # 调试打印
        #     print(case["sql_check"])
        #     print(case["sql_expected"])
        #     conn = pymysql.Connect(
        #         host="127.0.0.1",
        #         port=3306,
        #         database="movie",
        #         user="root",
        #         password="123456",
        #         charset="utf8"
        #     )
        #     cur = conn.cursor()
        #     cur.execute(case["sql_check"])
        #     result = cur.fetchone()
        #     cur.close()
        #     conn.close()
        #     assert result[0] == (case["sql_expected"])



