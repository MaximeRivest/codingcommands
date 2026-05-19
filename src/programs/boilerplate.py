import dspy

lm = dspy.LM("openai/gpt-4o-mini")
dspy.configure(lm=lm)

sig = dspy.Signature(
    "library_framework_name, project_tree, project_files, retrieved_context -> boilerplate",
    "Generate boilerplate code for a library/framework, adapted to the current project."
)

BoilerplateGenerator = dspy.Predict(sig)

result = BoilerplateGenerator(question="What is DSPy?")
print(result.answer)