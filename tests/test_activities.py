from techie_kidz.activities import counting_activity, sorting_activity, chart_activity
import pytest

def test_counting_has_rows(): assert counting_activity(3).count("How many stars?")==3
def test_counting_rejects_zero():
    with pytest.raises(ValueError): counting_activity(0)
def test_sorting_and_chart_render(): assert "Sort-a-Saurus" in sorting_activity() and "Favourite fruit" in chart_activity()
