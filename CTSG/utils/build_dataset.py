import csv
import os

from bigram_type import all_vulnerabilities_types_opcodes, abstract_rules
from utils.aggregation_sequences import get_aggregated_scenarios
from utils.build_cfg_utils import get_processed_cfg
from utils.build_graph import get_aggregated_contract_tree
from utils.extract_scenarios import get_each_scenario, pre_process_cfg


def get_contract_info_by_path(sc_path):
    contract_graph_info = {}
    processed_cfg = get_processed_cfg(sc_path)
    for contract_info in processed_cfg:
        for contract_name, cfg in contract_info.items():
            all_scenarios = get_each_scenario(cfg=cfg)
            aggregated_scenarios = get_aggregated_scenarios(all_scenarios, cfg)
            cfg_dict = pre_process_cfg(cfg)
            aggregated_contract_tree = get_aggregated_contract_tree(aggregated_scenarios, cfg_dict)
            contract_graph_info[contract_name] = aggregated_contract_tree
    return contract_graph_info


def save_contract_info_to_csv(sol_file_contract_info, csv_path, vulnerability_opcodes):

    with open(csv_path, mode='a', newline='') as file:
        writer = csv.writer(file)

        if not csv_path or file.tell() == 0:
            writer.writerow(['contract_name','end_pc','label','features','jump_target'])

        for contract_name, contract_info in sol_file_contract_info.items():
            contract_info = sorted(contract_info, key=lambda contract: contract.end)

            for aggregated_node in contract_info:
                end_pc = aggregated_node.end
                label = '0'
                intersection = [item for item in vulnerability_opcodes if item in aggregated_node.instructions]
                if len(intersection) > 0:
                    label = '1'
                features = ','.join(map(str, aggregated_node.features))
                jump_target = ','.join(map(str, aggregated_node.jump_target))

                writer.writerow([contract_name, end_pc, label, features, jump_target])
    print(f"数据已经保存到 {csv_path}")


def process_data(contract_dir, data_dir, vulnerability_opcodes):
    for root, dirs, files in os.walk(contract_dir):
        for file in files:
            if file.endswith('.sol'):
                sol_path = root + file
                csv_path = os.path.join(data_dir, 'train.csv')
                sol_file_contract_info = get_contract_info_by_path(sol_path)
                save_contract_info_to_csv(sol_file_contract_info, csv_path, vulnerability_opcodes)


if __name__ == '__main__':
    # reentrancy
    reentrancy_contract_dir = "/home/long/my_pro/contracts/reentrancy/"
    reentrancy_data_dir = "/home/long/my_pro/data/reentrancy/"
    reentrancy_opcodes = all_vulnerabilities_types_opcodes['reentrancy_opcodes']

    process_data(reentrancy_contract_dir, reentrancy_data_dir, reentrancy_opcodes)

    # overflow
    overflow_contract_dir = "/home/long/my_pro/contracts/overflow/"
    overflow_data_dir = "/home/long/my_pro/data/overflow/"
    overflow_opcodes = abstract_rules['ARITHMETIC']

    process_data(overflow_contract_dir, overflow_data_dir, overflow_opcodes)


    # access_control
    access_control_contract_dir = "/home/long/my_pro/contracts/access_control/"
    access_control_data_dir = "/home/long/my_pro/data/access_control/"
    access_control_opcodes = all_vulnerabilities_types_opcodes['access_control_opcodes']

    process_data(access_control_contract_dir, access_control_data_dir, access_control_opcodes)

