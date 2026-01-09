import torch
import torch.optim as optim
from sklearn.metrics import precision_score, recall_score, f1_score
from gcn_model.gcn import GCN
from gcn_model.graph_data import load_dataset


def train(model, train_loader, optimizer, criterion):
    model.train()
    total_loss = 0
    all_preds = []
    all_labels = []

    for data in train_loader:
        optimizer.zero_grad()
        out = model(data.x, data.edge_index)
        loss = criterion(out, data.y.long())
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

        # 计算预测结果和标签
        _, pred = out.max(dim=1)  # 得到预测结果（每个节点的类别）
        all_preds.append(pred)
        all_labels.append(data.y)

    # 计算所有的指标
    all_preds = torch.cat(all_preds, dim=0)
    all_labels = torch.cat(all_labels, dim=0)

    accuracy = (all_preds == all_labels).sum().item() / len(all_labels)
    precision = precision_score(all_labels.cpu(), all_preds.cpu(), average='macro', zero_division=1)
    recall = recall_score(all_labels.cpu(), all_preds.cpu(), average='macro', zero_division=1)
    f1 = f1_score(all_labels.cpu(), all_preds.cpu(), average='macro', zero_division=1)

    return total_loss / len(train_loader), accuracy, precision, recall, f1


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

    train_loader, test_loader = load_dataset(batch_size=32)

    model = GCN(input_dim=1606, hidden_dim=64, output_dim=2)  # 假设输入维度是1606，输出有3个类别
    optimizer = optim.Adam(model.parameters(), lr=0.01, weight_decay=5e-4)
    criterion = torch.nn.CrossEntropyLoss()

    epochs = 200
    for epoch in range(epochs):
        train_loss, train_acc, train_precision, train_recall, train_f1 = train(model, train_loader, optimizer, criterion)
        print(f'Epoch {epoch+1}/{epochs}, Loss: {train_loss:.4f}, Accuracy: {train_acc:.4f}, Precision: {train_precision:.4f}, Recall: {train_recall:.4f}, F1-score: {train_f1:.4f}')

    # 训练完成后保存模型
    torch.save(model.state_dict(), 'model.pth')

    # 测试集评估
    test_acc, test_precision, test_recall, test_f1 = test(model, test_loader)
    print(f'Test Accuracy: {test_acc:.4f}, Test Precision: {test_precision:.4f}, Test Recall: {test_recall:.4f}, Test F1-score: {test_f1:.4f}')
