import json
try:
    with open('score_system.json', 'r', encoding='utf-8') as f:
        score_system = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    score_system = {}
def input_score():
    while True:
        try:
            score = float(input("TA的成绩是"))
            if 0 <= score <= 100:
                return score
            print("请输入正确的成绩（0~100）")

        except ValueError:
            print("无效输入，请输入数字")
def add_score():
    name = input("你要添加谁的成绩：")
    score = input_score()
    score_system[name] = score
    print(f"目前的系统储存为：{score_system}")

def delete_score():
    name = input("你要删除谁的成绩：")
    if name in score_system:
        del score_system[name]
        print(f"{name}的成绩删除成功！")
        print(f"目前的系统储存为：{score_system}")
    else:
        print("该同学成绩不在系统内")

def change_score():
    name = input("你要修改谁的成绩：")
    if name in score_system:
        score = input_score()
        score_system[name] = score
        print(f"目前的系统储存为：{score_system}")
    else:
        print("该同学成绩不在系统内")

def query_score():
    name = input("你要查询谁的成绩？")
    if name in score_system:
        print(f"{name}的成绩为{score_system[name]}")
    else:
        print("该同学成绩不在系统内")

def get_average_score():
    if not score_system:
        return 0
    total = sum(score_system.values())
    return total / len(score_system)

def show_average_score():
    print(f"班级平均分为{get_average_score()}")

def get_max_min_score():
    max_name = max(score_system, key=score_system.get)
    max_score = score_system[max_name]
    min_name = min(score_system, key=score_system.get)
    min_score = score_system[min_name]
    return (max_name, max_score, min_name, min_score)

def show_max_min_score():
    if not score_system:
        print("暂无数据")
        return
    max_name, max_score, min_name, min_score = get_max_min_score()
    print(f"""最高分：{max_name}:{max_score}
最低分：{min_name}:{min_score}""")

def rank_score():
    if not score_system:
        print("暂无数据")
        return

    sorted_score_system = sorted(score_system.items(), key=lambda x: x[1], reverse=True)
    for rank, (name, score) in enumerate(sorted_score_system,start=1):
        print(f"第{rank}名 {name}:{score}")

def show_all():
    if not score_system:
        print("暂无数据")
        return

    for name, score in score_system.items():
        print(f"{name}: {score}")

def grade_classification():
    excellent = 0
    good = 0
    passing = 0
    fail = 0
    if not score_system:
        print("暂无数据")
        return
    for score in score_system.values():
        if score >= 90:
            excellent += 1
        elif 80 <= score <90:
            good += 1
        elif 60 <= score <80:
            passing += 1
        else:
            fail += 1
    print(f"""优秀：{excellent}人
良好：{good}人
及格：{passing}人
不及格：{fail}人""")

def keyword_search():
    keyword = input("请输入学生姓名的关键词")
    n = 0
    print("搜索结果：")
    for name in score_system.keys():
        if keyword in name:
            n += 1
            print(f"{n}.{name}")
    if n == 0:
        print("没有匹配的学生")

def report_export():
    if not score_system:
        print("暂无数据")
        return
    with open("report.txt","w",encoding="utf-8") as file:
        max_name, max_score, min_name, min_score = get_max_min_score()
        file.write(f"""班级人数：{len(score_system)}
平均分：{get_average_score()}
最高分：{max_name}：{max_score}
最低分：{min_name}：{min_score}""")
    print("已导出")

while True:
    user_input = input("""这是学生成绩管理系统
    输入“1“录入成绩
    输入“2”删除成绩
    输入“3”修改成绩
    输入“4”查询成绩
    输入“5”计算平均分
    输入“6”显示最高分和最低分
    输入“7”显示排行榜
    输入“8”显示所有学生
    输入“9”显示成绩等级统计
    输入“10”学生姓名关键词搜索
    输入“11”导出成绩报告
    输入“q"退出""")
    if user_input == "q":
        with open('score_system.json','w',encoding='utf-8') as f:
            json.dump(score_system, f, ensure_ascii=False, indent=2)
        break
    elif user_input == "1":
        add_score()
    elif user_input == "2":
        delete_score()
    elif user_input == "3":
        change_score()
    elif user_input == "4":
        query_score()
    elif user_input == "5":
        show_average_score()
    elif user_input == "6":
        show_max_min_score()
    elif user_input == "7":
        rank_score()
    elif user_input == "8":
        show_all()
    elif user_input == "9":
        grade_classification()
    elif user_input == "10":
        keyword_search()
    elif user_input == "11":
        report_export()
    else:
        print("请输入正确的指令")



