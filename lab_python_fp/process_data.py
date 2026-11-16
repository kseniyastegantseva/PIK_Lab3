"""Обработка списка вакансий с помощью функций из предыдущих задач."""

import json
import sys

from lab_python_fp.cm_timer import cm_timer_1
from lab_python_fp.field import field
from lab_python_fp.gen_random import gen_random
from lab_python_fp.print_result import print_result
from lab_python_fp.unique import Unique


@print_result
def f1(arg):
    return sorted(Unique(field(arg, "job-name"), ignore_case=True), key=lambda name: name.lower())


@print_result
def f2(arg):
    return list(filter(lambda name: name.lower().startswith("программист"), arg))


@print_result
def f3(arg):
    return list(map(lambda name: name + " с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100000, 200000)
    return [f"{name}, зарплата {salary} руб." for name, salary in zip(arg, salaries)]


def main():
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = "data_light.json"

    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    with cm_timer_1():
        f4(f3(f2(f1(data))))


if __name__ == "__main__":
    main()
