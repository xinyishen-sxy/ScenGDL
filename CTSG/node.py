import nltk
import six

from utils.build_features import get_bigrams_by_compute_equation, get_index_by_specific_value, \
    get_specific_value_by_ins_tuple


class Node:
    def __init__(self, start_pc, end_pc):
        self.features = None
        # self.access_control_features = None
        # self.overflow_features = None
        # self.reentrancy_features = None
        self.start = start_pc
        self.end = end_pc
        self.instructions = []
        self.jump_target = []
        self.bigram_features = []
        self.abstract_instructions = []

    def set_dimension(self, dimension):
        self.features = [0] * dimension

    def set_feature(self, index):
        self.features[index] += 1

    # def set_dimension_access_control(self, dimension):
    #     self.access_control_features = [0] * dimension
    #
    # def set_feature_access_control(self, index):
    #     self.access_control_features[index] += 1
    #
    # def set_dimension_overflow(self, dimension):
    #     self.overflow_features = [0] * dimension
    #
    # def set_feature_overflow(self, index):
    #     self.overflow_features[index] += 1
    #
    # def set_dimension_reentrancy(self, dimension):
    #     self.reentrancy_features = [0] * dimension
    #
    # def set_feature_reentrancy(self, index):
    #     self.reentrancy_features[index] += 1

    def add_jump_target(self, target_pc):
        self.jump_target.append(target_pc)

    def get_start_pc(self):
        return self.start

    def get_end_pc(self):
        return self.end

    def add_instruction(self, instruction):
        self.instructions.append(instruction)

    def get_instructions(self):
        return self.instructions

    def get_bigram_features(self):
        return self.bigram_features

    def display(self):
        six.print_("================")
        six.print_("start address: %d" % self.start)
        six.print_("end address: %d" % self.end)
        for instr in self.instructions:
            six.print_(instr)

    def build_bigram_features(self):
        instructions = self.get_instructions()
        self.bigram_features = list(nltk.bigrams(instructions))

    def build_features(self):
        bigrams = get_bigrams_by_compute_equation()
        # overflow_bigrams = get_bigrams_by_compute_equation('overflow_opcodes')
        # reentrancy_bigrams = get_bigrams_by_compute_equation('reentrancy_opcodes')
        # access_control_bigrams = get_bigrams_by_compute_equation('access_control_opcodes')
        self.set_features(bigrams)
        # self.build_overflow_features(overflow_bigrams)
        # self.build_access_control_features(access_control_bigrams)
        # self.build_reentrancy_features(reentrancy_bigrams)

    def set_features(self, bigrams):
        self.set_dimension(len(bigrams))
        for ins_tuple in self.get_bigram_features():
            value = get_specific_value_by_ins_tuple(ins_tuple)
            index = get_index_by_specific_value(value, bigrams)
            if index is None:
                pass
            else:
                self.set_feature(index)
    # def build_overflow_features(self, overflow_bigrams):
    #     self.set_dimension_overflow(len(overflow_bigrams))
    #     for ins_tuple in self.get_bigram_features():
    #         value = get_specific_value_by_ins_tuple(ins_tuple)
    #         index = get_index_by_specific_value(value, overflow_bigrams)
    #         if index is None:
    #             pass
    #         else:
    #             self.set_feature_overflow(index)
    #
    # def build_access_control_features(self, access_control_bigrams):
    #     self.set_dimension_access_control(len(access_control_bigrams))
    #     for ins_tuple in self.get_bigram_features():
    #         value = get_specific_value_by_ins_tuple(ins_tuple)
    #         index = get_index_by_specific_value(value, access_control_bigrams)
    #         if index is None:
    #             pass
    #         else:
    #             self.set_feature_access_control(index)
    #
    # def build_reentrancy_features(self, reentrancy_bigrams):
    #     self.set_dimension_reentrancy(len(reentrancy_bigrams))
    #     for ins_tuple in self.get_bigram_features():
    #         value = get_specific_value_by_ins_tuple(ins_tuple)
    #         index = get_index_by_specific_value(value, reentrancy_bigrams)
    #         if index is None:
    #             pass
    #         else:
    #             self.set_feature_reentrancy(index)
