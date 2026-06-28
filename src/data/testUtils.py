class UnitTestUtils:
    @staticmethod
    def assertDataFrameEquality(df1, df2):
        assert df1.schema == df2.schema, "DataFrames have different schemas"
        assert df1.count() == df2.count(), "DataFrames have different row counts"
        for col in df1.columns:
            assert df1.select(col).collect() == df2.select(col).collect(), f"DataFrames differ in column: {col}"

    @staticmethod
    def assertDataFrameRowCount(df, expected_count):
        assert df.count() > expected_count, f"DataFrame row count is {df.count()}, expected {expected_count}"
