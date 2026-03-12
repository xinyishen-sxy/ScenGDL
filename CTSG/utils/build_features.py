from bigram_type import abstract_opcodes, all_vulnerabilities_types_opcodes, terminated_opcodes, abstract_rules


def get_abstract_rules():
    return abstract_rules


def get_all_abstracted_opcodes():
    return abstract_opcodes


def get_terminated_opcodes():
    return terminated_opcodes


def get_vulnerabilities_opcodes():
    temp_opcodes = []
    for value in all_vulnerabilities_types_opcodes.values():
        temp = value
        temp_opcodes += temp
    vulnerabilities_opcodes = temp_opcodes
    # vulnerabilities_opcodes = all_vulnerabilities_types_opcodes.get(name)
    return list(set(vulnerabilities_opcodes))


def combine_bigram(opcode_list1, opcode_list2):
    bigram_list = []
    for op1 in opcode_list1:
        for op2 in opcode_list2:
            bigram_list.append(op1 + "," + op2)
    return bigram_list


def get_secondary_opcodes(vulnerability_opcodes):
    secondary_opcodes = list(set(get_all_abstracted_opcodes()) - set(vulnerability_opcodes))
    return secondary_opcodes


def get_sorted_bigrams(bigrams):
    sorted_bigrams = sorted(bigrams, key=lambda
        x: (
        x.split(',')[0][0].lower(),
        x.split(',')[0][1].lower(),
        x.split(',')[0][-1].lower(),
        x.split(',')[0][-2].lower(),
        x.split(',')[1][0].lower(),
        x.split(',')[1][1].lower(),
        x.split(',')[1][-1].lower(),
        x.split(',')[1][-2].lower(),
    )
                            )
    return sorted_bigrams


def get_bigrams_by_compute_equation():
    all_abstracted_opcodes = get_all_abstracted_opcodes()
    terminate_opcodes = get_terminated_opcodes()
    all_bigrams = combine_bigram(all_abstracted_opcodes, all_abstracted_opcodes)
    opcodes = get_vulnerabilities_opcodes()
    beside_opcodes = get_secondary_opcodes(opcodes)
    beside_bigrams = combine_bigram(beside_opcodes, beside_opcodes)
    bigrams = list(set(all_bigrams) - set(beside_bigrams) \
                   - set(combine_bigram(terminate_opcodes, opcodes)))
    sorted_bigrams = get_sorted_bigrams(bigrams)
    return sorted_bigrams


def get_index_by_specific_value(sv, bigrams):
    value_to_index = {value: idx for idx, value in enumerate(bigrams)}
    return value_to_index.get(sv, None)


def get_key_by_value_in_list(ins):
    abstract_rules = get_abstract_rules()
    for key, value_list in abstract_rules.items():
        if ins in value_list:
            return key
    return ""


def get_specific_value_by_ins_tuple(ins_tuple):
    ins_1 = ins_tuple[0].split(" ")[0]
    ins_2 = ins_tuple[1].split(" ")[0]
    res = str(get_key_by_value_in_list(ins_1)) + "," + str(get_key_by_value_in_list(ins_2))
    return res


if __name__ == '__main__':
    vul1 = 'overflow_opcodes'
    vul2 = 'reentrancy_opcodes'
    vul3 = 'access_control_opcodes'

    print()
