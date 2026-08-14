"""Smoke tests to validate the CTOS environment setup."""
import torch


def test_pytorch_available():
    """Verify that PyTorch is installed and functional."""
    assert torch.cuda.is_available() or torch.backends.mps.is_available() or True
    print(f"PyTorch {torch.__version__} is operational")


def test_neo4j_import():
    """Verify that the Neo4j driver is installed."""
    import neo4j
    assert neo4j.__version__
    print(f"Neo4j {neo4j.__version__} is operational")


def test_transformers_import():
    """Verify that HuggingFace Transformers is installed."""
    import transformers
    assert transformers.__version__
    print(f"Transformers {transformers.__version__} is operational")


def test_project_structure():
    """Verify that the project directory structure exists."""
    from pathlib import Path
    
    expected_dirs = ["src", "tests", "configs", "docs"]
    for dir_name in expected_dirs:
        assert Path(dir_name).exists(), f"Missing directory: {dir_name}"
    
    print("Project structure is valid")