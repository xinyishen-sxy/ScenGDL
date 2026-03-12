from utils.build_cfg_utils import get_processed_cfg


def dfs(node, scenario, all_scenarios, visited, cfg_dict):
    scenario.append(node)
    visited.add(node)

    # 如果当前节点的出度为0，表示到达了一个叶子节点
    if len(node.jump_target) == 0:
        all_scenarios.append(list(scenario))
    else:
        for neighbor in node.jump_target:
            if cfg_dict[neighbor] not in visited:
                dfs(cfg_dict[neighbor], scenario, all_scenarios, visited, cfg_dict)
    # 回溯
    scenario.pop()
    visited.remove(node)


def pre_process_cfg(cfg):
    cfg_dict = {}
    for node in cfg:
        key = node.start
        cfg_dict[key] = node
    return cfg_dict


def get_each_scenario(cfg):
    cfg_dict = pre_process_cfg(cfg)
    all_scenarios = []
    scenario = []
    visited = set()
    dfs(cfg[0], scenario, all_scenarios, visited, cfg_dict)
    return all_scenarios


if __name__ == '__main__':
    sc = "/home/long/contracts/overflow.sol"
    processed_cfg = get_processed_cfg(sc)
    for contract_info in processed_cfg:
        for contract_name, cfg in contract_info.items():
            all_scenarios = get_each_scenario(cfg=cfg)
