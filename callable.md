https://stackoverflow.com/questions/29760200/why-is-the-callable-abc-in-the-collections-abc-module

It feels weird at first, but yes, `Callable` is appropriate here.

In Python typing, `Callable` means “something you can call with these arguments and that returns this type.” That includes:

- functions
- lambdas
- callable objects
- classes, because calling a class constructs an instance

So this class:

```python
DefaultDocTemplate(output_path, report)
```

is a callable from the type checker’s point of view. It takes `(Path, ReportData)` and returns a `DefaultDocTemplate`, which is also a `BaseReportDocTemplate`.

That said, there are two reasonable typing styles here.

**Option 1: Callable factory, most practical here**

```python
from collections.abc import Callable

DocTemplateFactory = Callable[[Path, ReportData], BaseReportDocTemplate]
```

This is best when you care about how the thing is used: “I call it with `Path, ReportData`, and I get a doc template back.”

That matches this code exactly:

```python
doc_template = doc_template_by_report_template[report.template]
return doc_template(output_path, report)
```

**Option 2: class type**

```python
doc_template_by_report_template: dict[ReportTemplate, type[BaseReportDocTemplate]] = {
    ...
}
```

This says the values are classes whose instances are `BaseReportDocTemplate`.

It looks more intuitive, but it may be less accurate here because `BaseReportDocTemplate.__init__` has a different signature than the subclasses. Some type checkers will complain when you call:

```python
doc_template(output_path, report)
```

because `type[BaseReportDocTemplate]` implies the constructor signature of the base class, not necessarily the subclass constructors.

So for this particular case, `Callable[[Path, ReportData], BaseReportDocTemplate]` is a good practice. It is not saying “this must be a function”; it is saying “this thing can be called like a factory.”
