from app.inference import predict_toxicity


def test_predict_toxicity_output_format():
    result = predict_toxicity("You are a great person")

    assert isinstance(result, dict)
    assert "label" in result
    assert "confidence" in result
    assert result["label"] in ["toxic", "non-toxic"]
    assert 0.0 <= result["confidence"] <= 1.0