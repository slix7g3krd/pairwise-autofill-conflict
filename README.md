# pairwise-autofill-conflict

## 领域

应用开发

## 主题

自动填充与受控表单冲突

## 说明

字段按语义标注、初始化按水合完成、作用域按表单标识。

## 目录

- `web/__init__.py`
- `web/autofill.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_autofill.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
