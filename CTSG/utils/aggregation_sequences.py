from utils.build_cfg_utils import get_processed_cfg
from utils.extract_scenarios import get_each_scenario, pre_process_cfg


def get_key_by_node(cfg_dict, node):
    for k, v in cfg_dict.items():
        if v == node:
            return k  # 返回第一个找到的 key
    return None  # 如果 value 不在字典中，返回 None


def get_node_by_key(cfg_dict, key):
    return cfg_dict.get(key, None)


def nodeSequence_to_keySequence(cfg_dict, node_list):
    keySequence = []
    for node in node_list:
        keySequence.append(get_key_by_node(cfg_dict, node))
    return keySequence


def pre_process_common_subsequences(common_subsequences):
    processed_subsequences = []
    for sequence in common_subsequences:
        if 0 in sequence:
            sequence.remove(0)
        if len(sequence) > 1:
            processed_subsequences.append(sequence)
    return processed_subsequences


def contains_sequence(seq1, seq2):
    for i in range(len(seq1) - len(seq2) + 1):
        if seq1[i:i+len(seq2)] == seq2:
            return True
    return False


def aggregated(seq1, seq2):
    i = 0
    while i < len(seq1):
        if seq1[i] == seq2[0]:
            if seq1[i:i+len(seq2)] == seq2:
                seq1[i:i+len(seq2)] = [seq2]
                i += len(seq2)
            else:
                i += 1
        else:
            i += 1
    return seq1


def aggregation(all_scenarios, common_subsequences, cfg_dict):
    aggregated_scenarios = []
    all_scenarios = sorted(all_scenarios,key=len)
    common_subsequences = sorted(common_subsequences,key=len, reverse=True)

    for scenario in all_scenarios:
        seq1 = nodeSequence_to_keySequence(cfg_dict, scenario)
        for com_subseq in common_subsequences:
            # 判断 scenario 是否包含 com_subseq 序列
            seq2 = com_subseq
            if contains_sequence(seq1, seq2):
                seq1 = aggregated(seq1, seq2)
        aggregated_scenarios.append(seq1)

    return aggregated_scenarios


def get_aggregated_scenarios(all_scenarios, cfg):
    cfg_dict = pre_process_cfg(cfg)

    # step1: 按长度排序
    sorted_all_scenarios = sorted(all_scenarios, key=len)
    # step2: 打擂台，求最长连续公共自序列
    common_subsequences = []
    i = 0
    while i < len(sorted_all_scenarios):
        j = i + 1
        while j < len(sorted_all_scenarios):
            # comp(seq[i], seq[j])
            subsequences = find_common_subsequences(
                                    nodeSequence_to_keySequence(cfg_dict, sorted_all_scenarios[i]),
                                    nodeSequence_to_keySequence(cfg_dict, sorted_all_scenarios[j]))
            common_subsequences += subsequences
            j = j + 1
        i = i + 1
    # 公共子序列去重操作
    common_subsequences = [list(item) for item in {tuple(sublist) for sublist in common_subsequences}]
    # 开始节点（默认pc为0）不能聚合，将其从公共子序列中删除，删除后并删除子序列长度为的1的序列
    common_subsequences = pre_process_common_subsequences(common_subsequences)
    # 聚合公共子序列
    aggregated_scenarios = aggregation(all_scenarios, common_subsequences, cfg_dict)
    return aggregated_scenarios


def find_common_subsequences(seq1, seq2):
    # 获取两个序列的长度
    len1, len2 = len(seq1), len(seq2)

    # 创建一个二维数组dp，其中dp[i][j]表示seq1[0..i-1]和seq2[0..j-1]的最长公共后缀长度
    dp = [[0] * (len2 + 1) for _ in range(len1 + 1)]

    # 存储所有符合条件的公共子序列
    common_subsequences = set()

    # 动态规划填充dp表
    for i in range(1, len1 + 1):
        for j in range(1, len2 + 1):
            if seq1[i - 1] == seq2[j - 1]:  # 如果字符匹配
                dp[i][j] = dp[i - 1][j - 1] + 1  # 延续公共子序列的长度
                # 如果长度大于等于2，保存这个子序列
                if dp[i][j] >= 2:
                    common_subsequences.add(tuple(seq1[i - dp[i][j]:i]))  # 添加子序列
            else:
                dp[i][j] = 0  # 不匹配则置为0

    return [list(subseq) for subseq in common_subsequences]


if __name__ == '__main__':
    sc = "/home/long/contracts/overflow.sol"
    processed_cfg = get_processed_cfg(sc)
    for contract_info in processed_cfg:
        for contract_name, cfg in contract_info.items():
            all_scenarios = get_each_scenario(cfg=cfg)
            aggregated_scenarios = get_aggregated_scenarios(all_scenarios, cfg)

    print("Hello Word!")
