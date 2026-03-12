

class Aggregated_Node:
    def __init__(self, start_pc, end_pc):
        self.features = None
        self.start = start_pc
        self.end = end_pc
        self.instructions = []
        self.jump_target = []
        # self.bigram_features = []
        # self.abstract_instructions = []

    def set_feartures(self, features):
        self.features = features

    def set_jump_target(self, jump_target):
        self.jump_target = jump_target

    def set_instructions(self, instructions):
        self.instructions = instructions
