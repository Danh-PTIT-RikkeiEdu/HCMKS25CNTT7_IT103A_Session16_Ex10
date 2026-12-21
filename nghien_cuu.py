"""Nghiên cứu báo cáo dùng collections.Counter và most_common."""
from collections import Counter
import random
import timeit
from ban_chay import make_sales, sales_report


def counter_report_raw(sales):
    counts = Counter()
    skipped = []
    for i in range(len(sales)):
        m = sales[i][0].strip().upper()
        q = sales[i][1].strip()
        if not m:
            skipped.append(f"Bỏ qua dòng {i + 1}: mã máy trống")
        elif not q.isdigit() or int(q) == 0:
            skipped.append(f"Bỏ qua dòng {i + 1}: số lượng '{sales[i][1]}' không hợp lệ")
        else:
            counts[m] += int(q)

    rows = counts.most_common()
    result = [f"{i + 1}. {rows[i][0]}: {rows[i][1]} máy" for i in range(len(rows))]
    return result + skipped


def counter_report_sorted(sales):
    counts = Counter()
    skipped = []
    for i in range(len(sales)):
        m = sales[i][0].strip().upper()
        q = sales[i][1].strip()
        if not m:
            skipped.append(f"Bỏ qua dòng {i + 1}: mã máy trống")
        elif not q.isdigit() or int(q) == 0:
            skipped.append(f"Bỏ qua dòng {i + 1}: số lượng '{sales[i][1]}' không hợp lệ")
        else:
            counts[m] += int(q)

    def sort_key(item):
        return (-item[1], item[0])

    rows = sorted(counts.items(), key=sort_key)
    result = [f"{i + 1}. {rows[i][0]}: {rows[i][1]} máy" for i in range(len(rows))]
    return result + skipped


def main():
    sample = make_sales()
    r_base = sales_report(sample)
    r_raw = counter_report_raw(sample)
    r_sorted = counter_report_sorted(sample)

    print("most_common() giống sales_report?:", r_raw == r_base)
    print("most_common() ra:", r_raw[:4])
    print("sorted(Counter.items()) giống sales_report?:", r_sorted == r_base)

    rng = random.Random(101)
    big = [("M%03d" % rng.randint(0, 199), str(rng.randint(1, 50))) for _ in range(200000)]

    def run_base():
        sales_report(big)

    def run_counter():
        counter_report_sorted(big)

    t_base = timeit.timeit(run_base, number=1)
    t_cnt = timeit.timeit(run_counter, number=1)
    print("200.000 dòng | sales_report (giây):", round(t_base, 4), "| Counter + sorted (giây):", round(t_cnt, 4))


if __name__ == "__main__":
    main()
