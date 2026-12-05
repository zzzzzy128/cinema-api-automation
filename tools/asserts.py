import logging

import jsonpath
from tools.send_request import send_sql_request
import allure

@allure.step("3.http响应断言")

def http_assert(case, res):
    if case["check"]:
        result = jsonpath.jsonpath(res.json(), case["check"])[0]
        logging.info(f"3.HTTP响应断言内容：实际结果({result}) == 预期结果({case['expected']})")
        # 添加allure附件
        allure.attach( f"HTTP断言：实际结果 {result}，预期结果 {case['expected']}",name="HTTP响应断言结果",attachment_type=allure.attachment_type.TEXT)
        assert result == case["expected"]
    else:
        logging.info(f"3.HTTP响应断言内容：预期结果({case['expected']}) 实际结果({res.text})")
        # 添加allure附件
        allure.attach(
            f"HTTP断言：预期结果 {case['expected']}，实际结果 {res.text}",
            name="HTTP响应断言结果",
            attachment_type=allure.attachment_type.TEXT)
        assert case["expected"] in res.text


def sql_assert(case):
    if case["sql_check"] and case["sql_expected"]:
        with allure.step("3.sql响应断言"):
            result = send_sql_request(case["sql_check"])
            logging.info(f"3.sql响应断言内容：实际结果({result}) == 预期结果({case['sql_expected']})")
            #添加allure附件
            allure.attach(
                f"SQL断言：实际结果 {result}，预期结果 {case['sql_expected']}",
                name="SQL响应断言结果",
                attachment_type=allure.attachment_type.TEXT)
            assert result == case["sql_expected"]

