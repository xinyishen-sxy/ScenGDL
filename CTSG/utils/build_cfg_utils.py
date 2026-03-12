from evm_cfg_builder import CFG

from node import Node
from utils.run_comand_utils import run_command_with_err, run_command
from myError import MyError


def get_version_by_sc(sc):
    version = None
    with open(sc) as file:
        lines = file.readlines()
        for line in lines:
            if line.startswith("pragma solidity"):
                line = line.replace("pragma solidity", "") \
                    .strip() \
                    .replace(";", "").strip() \
                    .replace("^", "").strip() \
                    .replace(">", "").strip() \
                    .replace("=", "").strip() \
                    .replace("<", "").strip()
                version = line.split(" ")[0]
                break;
    return version


def get_sc_version(sc):
    version = "0.4.2"  # default
    temp_version = get_version_by_sc(sc)
    if temp_version is not None:
        version = temp_version
    return version


def change_solc_version_by_sc(sc):
    is_succ = True
    version = get_sc_version(sc)
    command = ("solc-select use %s" % version)
    out, err = run_command_with_err(command)
    if err:
        print("Not install version: %s" % version)
        is_succ = False
    return is_succ


def get_contact_and_bytecode_dic_list(out_list):
    contract_and_bytecode_list = []
    i = 0
    temp_dict = {}
    while i < len(out_list):
        if i % 2 == 0:
            key = out_list[i].split(":")[-1].strip()
            value = out_list[i + 1].split(":")[-1].strip()
            temp_dict[key] = value
            contract_and_bytecode_list.append(temp_dict)
            i += 2
            temp_dict = {}
    return contract_and_bytecode_list


def get_bytecode_by_sc(sc):
    command = ("solc --bin-runtime %s" % sc)
    # 切换solc的版本
    flag = change_solc_version_by_sc(sc)
    if not flag:
        raise MyError("switching solc version fail.")
    out = run_command(command)
    if not out:
        raise MyError("Compiling %s fail." % sc)
    out_list = out.replace("\n", "").split("=======")[1:]
    contract_and_bytecode_list = get_contact_and_bytecode_dic_list(out_list)
    return contract_and_bytecode_list


def build_cfg(contract_and_bytecode_list):
    cfg_info = {}
    for contract_and_bytecode in contract_and_bytecode_list:
        for contract_name, bytecode in contract_and_bytecode.items():
            cfg = CFG(bytecode)
            cfg_info[contract_name] = cfg
    return cfg_info


def install_all_solc_version():
    all_versions = ["0.4.0", "0.4.1", "0.4.2", "0.4.3", "0.4.4", "0.4.5", "0.4.6",
                    "0.4.7", "0.4.8", "0.4.9", "0.4.10", "0.4.11", "0.4.12", "0.4.13",
                    "0.4.14", "0.4.15", "0.4.16", "0.4.17", "0.4.18", "0.4.19", "0.4.20",
                    "0.4.21", "0.4.22", "0.4.23", "0.4.24", "0.4.25", "0.4.26", "0.5.0",
                    "0.5.1", "0.5.2", "0.5.3", "0.5.4", "0.5.5", "0.5.6", "0.5.7", "0.5.8",
                    "0.5.9", "0.5.10", "0.5.11", "0.5.12", "0.5.13", "0.5.14", "0.5.15", "0.5.16",
                    "0.5.17", "0.6.0", "0.6.1", "0.6.2", "0.6.3", "0.6.4", "0.6.5", "0.6.6", "0.6.7",
                    "0.6.8", "0.6.9", "0.6.10", "0.6.11", "0.6.12", "0.7.0", "0.7.1", "0.7.2",
                    "0.7.3", "0.7.4", "0.7.5", "0.7.6", "0.8.0", "0.8.1", "0.8.2", "0.8.3",
                    "0.8.4", "0.8.5", "0.8.6", "0.8.7", "0.8.8", "0.8.9", "0.8.10", "0.8.11",
                    "0.8.12", "0.8.13", "0.8.14", "0.8.15", "0.8.16", "0.8.17", "0.8.18",
                    "0.8.19", "0.8.20", "0.8.21", "0.8.22", "0.8.23", "0.8.24", "0.8.25",
                    "0.8.26", "0.8.27", "0.8.28"]
    for version in all_versions:
        command = ("solc-select install %s" % version)
        print("Installing version: %s" % version)
        out, err = run_command_with_err(command)
        if err:
            print("version: %s install fail" % version)
        else:
            print("version: %s install successful!" % version)


def get_edges_by_nodes(nodes):
    edges = {}
    value_key_nodes = {v: k for k, v in nodes.items()}
    for pc, node in nodes.items():
        temp = []
        for child in node.all_outgoing_basic_blocks:
            temp.append(value_key_nodes[child])
        edges[pc] = temp
    return edges


def get_nodes_by_cfg(cfg):
    nodes = {}
    basic_blocks = sorted(cfg.basic_blocks, key=lambda x: x.start.pc)
    i = 0
    while i < len(basic_blocks):
        key = basic_blocks[i].start.pc
        nodes[key] = basic_blocks[i]
        i += 1
    return nodes


def get_processed_cfg_by_contract_info(contract_info_list):
    results = []
    for contract_info in contract_info_list:
        for contract_name, nodes_and_edges in contract_info.items():
            temp_contract_info = {}
            nodes = []
            for start_pc, node in nodes_and_edges['nodes'].items():
                new_node = Node(start_pc, node.end.pc)
                for instruction in node.instructions:
                    new_node.add_instruction(str(instruction))
                for target_jump in nodes_and_edges['edges'][node.start.pc]:
                    new_node.add_jump_target(target_jump)
                new_node.build_bigram_features()
                new_node.build_features()
                nodes.append(new_node)
            temp_contract_info[contract_name] = nodes
            results.append(temp_contract_info)
    return results


def get_nodes_and_edges_by_cfg(cfg_info):
    contract_info_list = []
    for contract_name, cfg in cfg_info.items():
        temp = {}
        temp_info = {}
        temp['nodes'] = get_nodes_by_cfg(cfg)
        temp['edges'] = get_edges_by_nodes(temp['nodes'])
        temp_info[contract_name] = temp
        contract_info_list.append(temp_info)
    processed_cfgs = get_processed_cfg_by_contract_info(contract_info_list)
    return processed_cfgs


def get_processed_cfg(sc):
    contract_and_bytecode_list = get_bytecode_by_sc(sc)  # contract name and corresponding bytecode
    cfg_info = build_cfg(contract_and_bytecode_list)
    processed_cfg = get_nodes_and_edges_by_cfg(cfg_info)
    return processed_cfg


if __name__ == '__main__':
    # install_all_solc_version()

    sc = "/home/long/contracts/overflow.sol"
    processed_cfg = get_processed_cfg(sc)

    print()
