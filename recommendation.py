from __future__ import annotations
from typing import List, Dict, Tuple
from products import Product


def compute_follow_patterns(carts: List[List[Product]]) -> Dict[str, Tuple[str, int]]:

    follow_counts: Dict[str, Dict[str, int]] = {}

    for cart in carts:
        for i in range(1, len(cart)):
            prev_id = cart[i - 1].id
            curr_id = cart[i].id

            if curr_id not in follow_counts:
                follow_counts[curr_id] = {}

            follow_counts[curr_id][prev_id] = follow_counts[curr_id].get(prev_id, 0) + 1

    result: Dict[str, Tuple[str, int]] = {}

    for curr_product, prev_dict in follow_counts.items():
        most_common_prev = max(prev_dict.items(), key=lambda x: x[1])
        result[curr_product] = most_common_prev  

    return result
