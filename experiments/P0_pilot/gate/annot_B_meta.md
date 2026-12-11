# 标注员元数据（标注乙 / B）

- **角色**：标注乙（B）
- **模型名和版本**：Gemini 4 Neon（Extra High 推理模式）
- **日期**：2026-11-29
- **是否读取本文件指定范围之外的文件**：否。仅读取了 `Gate_Annotator_Prompt.md`、`experiments/P0_pilot/gate/materials_blind.csv` 与 `experiments/P0_pilot/gate/scoring_blind.csv`（初始步骤仅列出工作区根目录文件名，未打开任何其他项目文件，未访问 `gate_key/`、任何结果/方案文件或其他标注员的输出）。

## 材料表（`annot_B_materials.csv`）

- **输入行数**：276
- **已标注行数**：276（`row_id` 与输入逐行一一对应）
- **q1 标签数目**：
  - `Y`：95
  - `N`：155
  - `?`：26
- **q2 标签数目**：
  - `Y`：140
  - `N`：101
  - `?`：35

## 评分表（`annot_B_scoring.csv`）

- **输入行数**：163
- **已标注行数**：163（`row_id` 与输入逐行一一对应）
- **label 标签数目**：
  - `GOLD`：116
  - `WRONG`：8
  - `OTHER`：24
  - `NONE`：9
  - `UNCLEAR`：6
