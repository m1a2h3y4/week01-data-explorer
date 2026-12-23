
import pandas as pd

from week01_data_explorer.explorer import explore_data


def create_sample_csv(tmp_path):
    data = {
        "Age": [25, 30, 35, 40, 45],
        "Department": ["IT", "HR", "IT", "Finance", "HR"],
        "MonthlyIncome": [5000, 6000, 7000, 8000, 9000],
    }

    df = pd.DataFrame(data)
    file_path = tmp_path / "sample.csv"
    df.to_csv(file_path, index=False)

    return file_path


def test_csv_is_read_correctly(tmp_path, monkeypatch):
    file_path = create_sample_csv(tmp_path)
    monkeypatch.chdir(tmp_path)

    explore_data(file_path)

    captured = pd.read_csv(file_path)
    assert len(captured) == 5


def test_row_and_column_count(tmp_path, monkeypatch, capsys):
    file_path = create_sample_csv(tmp_path)
    monkeypatch.chdir(tmp_path)

    explore_data(file_path)

    output = capsys.readouterr().out

    assert "Number of rows: 5" in output
    assert "Number of columns: 3" in output


def test_missing_values_reported(tmp_path, monkeypatch, capsys):
    file_path = tmp_path / "missing.csv"

    df = pd.DataFrame({
        "Age": [25, None, 35],
        "Department": ["IT", "HR", "Finance"],
        "MonthlyIncome": [5000, 6000, 7000],
    })

    df.to_csv(file_path, index=False)
    monkeypatch.chdir(tmp_path)

    explore_data(file_path)

    output = capsys.readouterr().out

    assert "Missing values:" in output
    assert "Age" in output
    assert "1" in output


def test_three_charts_created(tmp_path, monkeypatch):
    file_path = create_sample_csv(tmp_path)
    monkeypatch.chdir(tmp_path)

    explore_data(file_path)

    assert (tmp_path / "outputs" / "age_distribution.png").exists()
    assert (tmp_path / "outputs" / "correlation_heatmap.png").exists()
    assert (tmp_path / "outputs" / "salary_by_department.png").exists()


def test_output_directory_created(tmp_path, monkeypatch):
    file_path = create_sample_csv(tmp_path)
    monkeypatch.chdir(tmp_path)

    explore_data(file_path)

    assert (tmp_path / "outputs").is_dir()
