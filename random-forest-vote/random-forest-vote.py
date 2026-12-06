import numpy as np

def random_forest_vote(predictions: list) -> list:
    """
    Returns the majority-vote label for every sample.
    """
    def max_occurence(input_list: list):
        hash = {}
        max_value = 0
        max_occ_value = None
        for ele in input_list:
            if ele in hash:
                # print(hash)
                hash[ele] += 1
            else:
                hash[ele] = 1
            # print(f"I reached ele: {ele}")
            if hash[ele] >= max_value:
                # print(f"I reached ele: {ele}")
                
                if max_occ_value is None:
                    max_occ_value = ele 
                if hash[ele] == max_value and ele < max_occ_value:
                    max_value = hash[ele]
                    # print(hash[ele], max_value, max_occ_value, ele)
                    max_occ_value = ele 
                elif hash[ele] > max_value:
                    # print(f"I reached > max_value: {ele}")
                    max_value = hash[ele]
                    max_occ_value = ele 
                # max_value = hash[ele]
                # print(max_occ_value)
                # else:
                #     pass
        return max_occ_value

    class_predicts = {}
    forest_predict = []
    predictions = np.asarray(predictions).T
    for i, pred in enumerate(list(predictions)):
        max_occ = max_occurence(pred)
        # print(max_occ)
        if max_occ in class_predicts:
            class_predicts[max_occ] += 1
        else:
            class_predicts[max_occ] = 1
        forest_predict.append(max_occ)
    return forest_predict
                
                