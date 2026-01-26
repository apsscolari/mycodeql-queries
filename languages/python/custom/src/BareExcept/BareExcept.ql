/**
 * @name Bare except clause
 * @description Using a bare 'except:' clause catches all exceptions including system exits and keyboard interrupts, making debugging difficult and potentially hiding real bugs.
 * @kind problem
 * @problem.severity warning
 * @precision high
 * @id py/bare-except
 * @tags maintainability
 *       code-quality
 *       external/cwe/cwe-396
 */

import python

from ExceptStmt except
where not exists(except.getType())
select except,
  "Avoid using bare 'except:' clauses. Specify exception types to catch only expected errors."
