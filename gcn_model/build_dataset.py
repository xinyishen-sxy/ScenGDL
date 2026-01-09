import numpy as np
import torch
import pandas as pd
from torch_geometric.data import Data, InMemoryDataset
from tqdm import tqdm


csv_path = 'C:\\Users\\helon\\Desktop\\my_pro\\data\\overflow\\train.csv'


def build_data(csv_path):
    data_list = []
    df = pd.read_csv(csv_path)

    df_test = df

    grouped = df_test.groupby('contract_name')

    for contract_name, group in tqdm(grouped):
        # 一个 group 代表的是一张图
        print("contract_name:", contract_name)

        labels = group.label.values.tolist()

        features = [np.array(s.split(','), dtype=int).tolist() for s in group.features.values.tolist()]

        jump_targets = group.jump_target.values.tolist()
        end_pc = group.end_pc.tolist()
        # re_index = LabelEncoder().fit_transform(group.end_pc).tolist()
        start = []
        end = []

        i = 0
        while i < len(jump_targets):
            if isinstance(jump_targets[i], float):
                pass
            elif isinstance(jump_targets[i], str):
                jpt = np.array(jump_targets[i].split(','), dtype=int).tolist()
                for jp in jpt:
                    # 通过 value 拿到 index
                    start_index = i
                    end_index = end_pc.index(jp)
                    start.append(start_index)
                    end.append(end_index)
            i += 1

        x = torch.tensor(features, dtype=torch.float)
        y = torch.tensor(labels, dtype=torch.float)
        edge_index = torch.tensor([start, end], dtype=torch.long)

        data = Data(x=x, y=y, edge_index=edge_index)
        data_list.append(data)
    return data_list


class BuildDataset(InMemoryDataset):
    def __init__(self, root, transform=None, pre_transform=None):
        # transform 就是数据增强，对每一个数据都执行，可以自己定义
        super(BuildDataset, self).__init__(root, transform, pre_transform)
        self.data, self.slices = torch.load(self.processed_paths[0])

    @property
    def raw_file_names(self):
        # 检查self.raw_dir目录下是否存在raw_file_names()属性方法放回的每个文件
        # 如果文件不存在，则调用download()方法执行原始文件下载
        return []

    @property
    def processed_file_names(self):
        # 检查self.process_dir目录下是否存在self.process_file_names()属性方法返回的所有文件
        # 没有就会走process
        return ['train.dataset']

    def download(self):
        pass

    # 在实际处理的过程中，只是需要对process方法进行重写即可
    def process(self):
        data_list = build_data(csv_path)
        # 调用现成的方法将结果转化为可以保存的格式
        data, slices = self.collate(data_list)
        # 保存data
        torch.save((data, slices), self.processed_paths[0])

