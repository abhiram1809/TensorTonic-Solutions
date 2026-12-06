import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    if not y_left and not y_right:
        return 0
    def gini_score(node: list):
        # node_np = np.asarray(node, dtype=float)
        length = len(node)
        # unique_vals = list(set(node)))
        hash_map = {}
        for ele in node:
            if ele in hash_map:
                hash_map[ele] += 1
            else:
                hash_map[ele] = 1
        sum_p_squared = 0
        for val in hash_map:
            share = hash_map[val]/length
            sum_p_squared += share**2
        
        return 1 - sum_p_squared
    
    nl, nr = len(y_left), len(y_right)
    N = nl + nr

    split_impurity = ((nl/N)*gini_score(y_left)) + ((nr/N)*gini_score(y_right))
    return split_impurity