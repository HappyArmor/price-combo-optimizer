from itertools import combinations_with_replacement
import heapq
import pandas as pd

# 设置显示参数
pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', 1000)

def find_best_discount_combos(products, threshold, discount, max_repeat=3, top_n=30):
    """
    查找给定满减规则下最划算的商品组合（允许重复购买）
    
    :param products: 商品列表 [("A", 60.95), ("B", 55.90), ...]
    :param threshold: 满减门槛(例如:100 或 250)
    :param discount: 满减金额（例如:15 或 30)
    :param max_repeat: 每种商品最多重复次数(默认:3)
    :param top_n: 返回前 N 个折扣最优组合
    :return: 包含组合详情的列表
    """
    best_heap = []
    product_names = [p[0] for p in products]
    product_prices = [p[1] for p in products]

    for r in range(2, min(len(products)*max_repeat + 1, 12)):  # 比如限制最多组合10件

        for indices in combinations_with_replacement(range(len(products)), r):
            combo = [products[i] for i in indices]
            total = sum(p[1] for p in combo)

            if total >= threshold:
                discounted = total - discount
                ratio = (total - discounted) / total
                heapq.heappush(best_heap, (discounted, -ratio, combo))

    # 获取折后价格最小、折扣最大组合
    top_combos = heapq.nsmallest(top_n, best_heap)

    result = []
    for discounted_price, neg_ratio, combo in top_combos:
        original_total = sum(p[1] for p in combo)
        product_list = [p[0] for p in combo]
        result.append({
            "products": product_list,
            "original_price": round(original_total, 2),
            "discounted_price": round(discounted_price, 2),
            "discount_ratio": round(-neg_ratio * 100, 2)
        })

    return result


# 示例：商品列表（可修改）
products = [
    # ("toki", 70),
    ("J/W 700ml", 46.75),
    # ("absolut", 47.9),
    ("grt sup", 49.95),
    ("vb btl", 50),
    ("J/W 1L", 64.90),
    ("蓝马 C",52.95),
    ("CC 7",44),
    ("红马 B", 56.5),
    ("stella",53),
    ("Dimple Scotch",54.95),
    ("Jameson 1L",74.95),
    ("J/W BLK 1L",81),
    ("J/W DB BLK 700ml",82.99),
    ("WOODFORD",67.95),
    ("Wild Turkey 1L",74.95),
    ("Capt 1L",64.90)
]

# 示例：多个满减策略
discount_schemes = [
    #{"threshold": 100, "discount": 15},
    {"threshold": 250, "discount": 30}
]

# 执行并打印每种策略下的最优折扣组合
for scheme in discount_schemes:
    print(f"\n📦 满{scheme['threshold']}减{scheme['discount']} 的最优组合：")
    result = find_best_discount_combos(products, threshold=scheme["threshold"], discount=scheme["discount"])
    df = pd.DataFrame(result)
    print(df)