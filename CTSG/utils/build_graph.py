from aggregated_node import Aggregated_Node
from utils.aggregation_sequences import get_aggregated_scenarios
from utils.build_cfg_utils import get_processed_cfg
from utils.extract_scenarios import get_each_scenario, pre_process_cfg


def aggregate_node(a_scen_list, i, cfg_dict):
    node = a_scen_list[i]
    new_features = []
    new_instructions = []
    for node1 in node:
        node2 = cfg_dict[node1]
        new_features.append(node2.features)
        new_instructions += node2.get_instructions()
    # features = [functools.reduce(operator.or_, values) for values in zip(*new_features)]
    features = [sum(values) for values in zip(*new_features)]
    aggregated_start_pc = cfg_dict[node[0]].get_start_pc()
    aggregated_end_pc = cfg_dict[node[-1]].get_end_pc()
    new_aggregated_node = Aggregated_Node(aggregated_start_pc, aggregated_end_pc)
    new_aggregated_node.set_feartures(features)
    new_aggregated_node.set_instructions(new_instructions)

    # s_1 = [item for sublist in a_scen_list for item in (sublist if isinstance(sublist, list) else [sublist])]
    # intersection = [item for item in s_1 if item in cfg_dict[node[-1]].jump_target]
    # if len(intersection) > 0:
    #     new_aggregated_node.set_jump_target(get_jump_target_end_pc(intersection[0], cfg_dict))

    j = i + 1
    s_1 = [item for sublist in a_scen_list for item in (sublist if isinstance(sublist, list) else [sublist])]
    # 获取 i 节点 jump_target 在本场景中的跳转节点位置
    intersection = [item for item in s_1 if item in cfg_dict[node[-1]].jump_target]

    if j >= len(a_scen_list):  # 目前 i 是场景的最后一个节点
        pass  # 不需要获取跳转位置
    else:  # 目前 i 不是场景的最后一个节点
        if isinstance(a_scen_list[j], list):  # 如果 j 是待聚合的场景
            s_2 = [item for sublist in a_scen_list for item in (sublist if isinstance(sublist, list) else [sublist])]
            # 获取聚合场景j的最后一个节点的 end_pc， 设置为上一个节点的 jump_target
            intersection_1 = [item for item in s_2 if item in cfg_dict[a_scen_list[j][-2]].jump_target]
            if len(intersection_1) > 0:
                new_aggregated_node.set_jump_target(get_jump_target_end_pc(intersection_1[0], cfg_dict))
        else:  # 如果 j 不是待聚合的场景
            if len(intersection) > 0:
                new_aggregated_node.set_jump_target(get_jump_target_end_pc(intersection[0], cfg_dict))

    return new_aggregated_node


def build_tree(aggregated_contract):
    tree_nodes = []
    nodes = []
    tmp = {}
    for aggregated_scenario in aggregated_contract:
        for node in aggregated_scenario:
            nodes.append(node)
            tmp[node.end] = set()

    for node in nodes:
        if not node.jump_target:
            pass
        else:
            tmp[node.end].add(node.jump_target)

    seen_start = set()
    seen_end = set()
    for node in nodes:
        if (node.end not in seen_end) or (node.start not in seen_start):
            # if node.end not in seen_end:
            #     temp_tree_node = {node.end: node}
            # else:
            #     temp_tree_node = {node.start: node}
            seen_end.add(node.end)
            seen_start.add(node.start)
            node.set_jump_target(list(tmp[node.end]))
            tree_nodes.append(node)
    # return sorted(tree_nodes, key=lambda x: list(x.keys())[0])
    return tree_nodes


def get_jump_target_end_pc(jump_target, cfg_dict):
    return cfg_dict[jump_target].end


def get_aggregated_contract_tree(aggregated_scenarios, cfg_dict):
    aggregated_contract = []
    for a_scen_list in aggregated_scenarios:
        aggregated_nodes = []
        i = 0
        while i < len(a_scen_list):
            if isinstance(a_scen_list[i], list): # 如果是list, 则聚合操作，获得节点
                sub_aggregated_node = aggregate_node(a_scen_list, i, cfg_dict)
                aggregated_nodes.append(sub_aggregated_node)
            elif isinstance(a_scen_list[i], int): # 如果是int, 则直接获得该节点
                node = cfg_dict[a_scen_list[i]]
                new_aggregated_node = Aggregated_Node(node.get_start_pc(), node.get_end_pc())
                new_aggregated_node.set_feartures(node.features)
                new_aggregated_node.set_instructions(node.instructions)

                j = i+1
                s_1 = [item for sublist in a_scen_list for item in (sublist if isinstance(sublist, list) else [sublist])]
                # 获取 i 节点 jump_target 在本场景中的跳转节点位置
                intersection = [item for item in s_1 if item in node.jump_target]

                if j >= len(a_scen_list): # 目前 i 是场景的最后一个节点
                    pass # 不需要获取跳转位置
                else: # 目前 i 不是场景的最后一个节点
                    if isinstance(a_scen_list[j], list): # 如果 j 是待聚合的场景
                        s_2 = [item for sublist in a_scen_list for item in (sublist if isinstance(sublist, list) else [sublist])]
                        # 获取聚合场景j的最后一个节点的 end_pc， 设置为上一个节点的 jump_target
                        intersection_1 = [item for item in s_2 if item in cfg_dict[a_scen_list[j][-2]].jump_target]
                        if len(intersection_1) > 0:
                            new_aggregated_node.set_jump_target(get_jump_target_end_pc(intersection_1[0], cfg_dict))
                    else: # 如果 j 不是待聚合的场景
                        if len(intersection) > 0:
                            new_aggregated_node.set_jump_target(get_jump_target_end_pc(intersection[0], cfg_dict))
                aggregated_nodes.append(new_aggregated_node)
            else:
                print("aggregated error!\n")
            i += 1
        aggregated_contract.append(aggregated_nodes)
    # 构造树
    aggregated_contract_tree = build_tree(aggregated_contract)
    return aggregated_contract_tree


if __name__ == '__main__':
    sc = "/home/long/contracts/overflow.sol"
    processed_cfg = get_processed_cfg(sc)
    contract_graph_info = {}
    for contract_info in processed_cfg:
        for contract_name, cfg in contract_info.items():
            all_scenarios = get_each_scenario(cfg=cfg)
            aggregated_scenarios = get_aggregated_scenarios(all_scenarios, cfg)
            cfg_dict = pre_process_cfg(cfg)
            aggregated_contract_tree = get_aggregated_contract_tree(aggregated_scenarios, cfg_dict)
            contract_graph_info[contract_name] = aggregated_contract_tree
    print("Hello Word!")