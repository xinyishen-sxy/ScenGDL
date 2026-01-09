import torch
from sklearn.metrics import precision_score, recall_score, f1_score

from gcn_model.gcn import GCN
from gcn_model.graph_data import load_dataset


def test(model, test_loader):
    model.eval()
    all_preds = []
    all_labels = []

    with torch.no_grad():
        for data in test_loader:
            out = model(data.x, data.edge_index)
            _, pred = out.max(dim=1)
            all_preds.append(pred)
            all_labels.append(data.y)

    # 计算所有的指标
    all_preds = torch.cat(all_preds, dim=0)
    all_labels = torch.cat(all_labels, dim=0)

    accuracy = (all_preds == all_labels).sum().item() / len(all_labels)
    precision = precision_score(all_labels.cpu(), all_preds.cpu(), average='macro', zero_division=1)
    recall = recall_score(all_labels.cpu(), all_preds.cpu(), average='macro', zero_division=1)
    f1 = f1_score(all_labels.cpu(), all_preds.cpu(), average='macro', zero_division=1)

    return accuracy, precision, recall, f1


if __name__ == '__main__':
    # 加载数据集
    train_loader, test_loader = load_dataset(batch_size=32)

    # 加载训练好的模型
    model = GCN(input_dim=1606, hidden_dim=64, output_dim=2)
    model.load_state_dict(torch.load('model.pth'))

    # 测试
    accuracy, precision, recall, f1 = test(model, test_loader)
    print(f'Test Accuracy: {accuracy:.4f}')
    print(f'Test Precision: {precision:.4f}')
    print(f'Test Recall: {recall:.4f}')
    print(f'Test F1-Score: {f1:.4f}')
