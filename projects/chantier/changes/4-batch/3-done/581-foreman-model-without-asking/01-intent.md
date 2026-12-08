# A costlier Foreman model can be started without asking the user

issue: https://github.com/gsemet/chantier/issues/582

On T3 Code, a Chief of Staff started the Foreman on a model far costlier than Sonnet, from a
loosely worded sentence of the user, without a clear question. No default Foreman model is
configured there and nothing refused it. The user found out from the batch's cost report.

Wanted: the Foreman, and any agent or session, never runs on a costlier model unless the user
said yes to a direct question.
