dt_model = DecisionTreeClassifier(
    criterion='entropy', max_depth=5, random_state=1)

rf_model = RandomForestClassifier(
    criterion='entropy', max_depth=5, random_state=1)

gb_model = GradientBoostingClassifier(
    max_depth=5, random_state=1)