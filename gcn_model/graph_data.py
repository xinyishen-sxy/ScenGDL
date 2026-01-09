
from torch_geometric.data import DataLoader

from gcn_model.build_dataset import BuildDataset


def load_dataset(batch_size=32):
    # 加载数据集
    dataset = BuildDataset(root="C:\\Users\\helon\\Desktop\\my_pro\\dataset\\overflow")

    # 切分数据集
    train_dataset = dataset[:len(dataset) // 2]
    test_dataset = dataset[len(dataset) // 2:]

    # 使用DataLoader进行批次化处理
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

    return train_loader, test_loader

