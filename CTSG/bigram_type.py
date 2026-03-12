# abstract rules
abstract_rules = {
    'ARITHMETIC': ['ADD', 'MUL', 'SUB', 'DIV', 'SDIV', 'MOD', 'SMOD', 'ADDMOD', 'MULMOD', 'EXP', 'SHL', 'SHR'],
    'COMPARISON': ['LT', 'GT', 'SLT', 'SGT', 'EQ', 'ISZERO'],
    'LOGIC': ['AND', 'OR', 'XOR', 'NOT'],
    'CONSTANT': ['BLOCKHASH', 'COINBASE', 'TIMESTAMP', 'NUMBER', 'PREVRANDAO', 'DIFFICULTY', 'GASLIMIT', 'CHAINID',
                 'SELFBALANCE', 'BASEFEE', 'BLOBHASH', 'BLOBBASEFEE'],
    'MSTORE': ['MSTORE', 'MSTORE8'],
    'SLOAD': ['SLOAD', 'TLOAD'],
    'SSTORE': ['SSTORE', 'TSTORE'],
    'CREATE': ['CREATE', 'CREATE2'],
    'PUSH': ['PUSH0', 'PUSH1', 'PUSH2', 'PUSH3', 'PUSH4', 'PUSH5', 'PUSH6', 'PUSH7', 'PUSH8', 'PUSH9', 'PUSH10',
             'PUSH11', 'PUSH12', 'PUSH13', 'PUSH14', 'PUSH15', 'PUSH16', 'PUSH17', 'PUSH18', 'PUSH19', 'PUSH20',
             'PUSH21', 'PUSH22', 'PUSH23', 'PUSH24', 'PUSH25', 'PUSH26', 'PUSH27', 'PUSH28', 'PUSH29', 'PUSH30',
             'PUSH31', 'PUSH32'],
    'DUP': ['DUP1', 'DUP2', 'DUP3', 'DUP4', 'DUP5', 'DUP6', 'DUP7', 'DUP8', 'DUP9', 'DUP10',
            'DUP11', 'DUP12', 'DUP13', 'DUP14', 'DUP15', 'DUP16'],
    'SWAP': ['SWAP1', 'SWAP2', 'SWAP3', 'SWAP4', 'SWAP5', 'SWAP6', 'SWAP7', 'SWAP8', 'SWAP9',
             'SWAP10', 'SWAP11', 'SWAP12', 'SWAP13', 'SWAP14', 'SWAP15', 'SWAP16'],
    'LOG': ['LOG0', 'LOG1', 'LOG2', 'LOG3', 'LOG4'],

    # different naming methods
    'KECCAK256': ['KECCAK256', 'SHA3'],
    'SELFDESDRUCT': ['SELFDESDRUCT', 'SUCIDE'],
}

# treated opcodes according to abstract rules
abstract_opcodes = ['STOP', 'ARITHMETIC', 'SIGNEXTEND', 'COMPARISON', 'LOGIC', 'BYTE',
                    'SAR', 'KECCAK256', 'ADDRESS', 'BALANCE', 'ORIGIN', 'CALLER', 'CALLVALUE', 'CALLDATALOAD',
                    'CALLDATASIZE', 'CALLDATACOPY', 'CODESIZE', 'CODECOPY', 'GASPRICE', 'EXTCODESIZE', 'EXTCODECOPY',
                    'RETURNDATASIZE', 'RETURNDATACOPY', 'EXTCODEHASH', 'CONSTANT', 'POP', 'MLOAD', 'MSTORE', 'SLOAD',
                    'SSTORE', 'JUMP', 'JUMPI', 'PC', 'MSIZE', 'GAS', 'JUMPDEST', 'MCOPY', 'PUSH', 'DUP', 'SWAP', 'LOG',
                    'CREATE', 'CALL', 'CALLCODE', 'RETURN', 'DELEGATECALL', 'STATICCALL', 'REVERT', 'INVALID',
                    'SELFDESDRUCT']
# abstract_opcodes = ['STOP', 'ARITHMETIC', 'SIGNEXTEND', 'COMPARISON',  'LOGIC', 'BYTE',
#                     'SAR', 'KECCAK256', 'ADDRESS', 'BALANCE', 'ORIGIN', 'CALLER', 'CALLVALUE', 'CALLDATALOAD',
#                     'CALLDATASIZE', 'CALLDATACOPY', 'CODESIZE', 'CODECOPY', 'GASPRICE', 'EXTCODESIZE', 'EXTCODECOPY',
#                     'RETURNDATASIZE', 'RETURNDATACOPY', 'EXTCODEHASH', 'CONSTANT', 'POP', 'MLOAD', 'MSTORE', 'SLOAD',
#                     'SSTORE', 'JUMP', 'JUMPI', 'PC', 'MSIZE', 'GAS', 'JUMPDEST', 'MCOPY', 'PUSH', 'DUP', 'SWAP', 'LOG',
#                     'CREATE', 'CALL', 'CALLCODE', 'RETURN', 'DELEGATECALL', 'STATICCALL', 'REVERT', 'INVALID',
#                     'SELFDESDRUCT']#50
# 'ADDRESS', 'BALANCE', 'ORIGIN'
# 'CODESIZE', 'CODECOPY', , 'EXTCODESIZE', 'EXTCODECOPY','RETURNDATASIZE', 'RETURNDATACOPY', 'EXTCODEHASH'
## related opcodes of different vulnerabilities
all_vulnerabilities_types_opcodes = {  # 22
    'overflow_opcodes': ['ARITHMETIC'],
    'reentrancy_opcodes': ['SSTORE', 'SLOAD', 'CALL', 'CALLCODE', 'STATICCALL', 'CALLVALUE', 'CALLDATACOPY',
                           'DELEGATECALL', 'CALLER', 'CALLDATASIZE', 'CALLDATALOAD'],
    'tx_origin_opcodes': ['ORIGIN'],
    'block_dependency_opcodes': ['CONSTANT'],
    'access_control_opcodes': ['MLOAD', 'MSTORE', 'SSTORE', 'PUSH', 'SLOAD', 'SWAP', 'DUP', 'MCOPY', 'POP'],
    'denial_service_opcodes': ['CONSTANT', 'GAS']
}

# The execution ends after the terminated opcodes, so the opcodes to be executed after them have no meanings.
# In the step of bigrams construction, the related pairs(terminated_opcodes, _) will be delete.
terminated_opcodes = ['STOP', 'RETURN', 'REVERT', 'INVALID', 'SELFDESDRUCT']

##任务
# 1.整理代码
# 2.整理思路
# 3.写映射关系的算法
