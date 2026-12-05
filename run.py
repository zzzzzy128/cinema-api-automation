# import requests
# session=requests.Session()
# login = {
#     "method": "post",
#     "url": "http://localhost:8080/user",
#     "params": None,
#     "data": {"method": "login","user_name": "admin", "user_pwd": "123456"},
#     "json": None,
#     "files": None,
#     "headers":{"Content-Type":"application/x-www-form-urlencoded"}
# }
# res1=session.request(**login)
# print(res1.text)





import os
import pytest

if __name__ == "__main__":
    pytest.main(["-vs","./script/test_runner.py","--alluredir","./report/json_report","--clean-alluredir"])
    os.system("allure generate ./report/json_report -o ./report/html_report --clean")


# add_schedule = {
#     "method": "post",
#     "url": "http://localhost:8080/user",
#     "params": None,
#     "data": {
#         "method":"addSchedule",
#         "movie_name":"叶问4：完结篇",
#         "cinema_name":"大地影院",
#         "hall_name":"一号厅",
#         "schedule_startTime":"2026-11-18 00:00",
#         "schedule_price":"20"
#     },
#     "json": None,
#     "files": None,
#     "headers":{"Content-Type":"application/x-www-form-urlencoded"}
# }
# res2 = session.request(**add_schedule)
# print(res2.text)





















# user_list = {
#     "method": "get",
#     "url": "http://127.0.0.1:8888/api/private/v1/users",
#     "params": None,
#     "data": {"pagenum": 1, "pagesize": 1},
#     "json": None,
#     "files": None,
#     "headers": None
# }
