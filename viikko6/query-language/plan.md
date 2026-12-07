## Plan with agent report

What did the agent’s first plan look like, and what was changed in it?
Did the agent follow the plan in the implementation phase?
Was the code produced by the agent understandable and clearly structured?
Did you learn something new in the exercise?

The agent's first plan was honestly quite confusing to read to me. Despite that, it does give the planned implementation in small steps with information about relevant files and verification. 
Code repetition still occurred although I had mentioned to avoid it clearly. The agent wanted to create a test() method for the QueryBuilder, which is completely unnecessary and event goes against the architecture of the class.
So that is what I changed. It also mentioned mapping all operations (<, >, =, <=, >=) to the method has_at_least and has_fewer_than, and I asked it to clarify how <=, > and = can be supported by those two methods, and it gave clear clarification.

The code implemented was clear and easy to understand. However, I still needed to make change after the code was implemented. I did not check the plan carefully enough, and it exported the parse() method to query_builder instead of matchers. 
At first, the return value of parse was builder instead of query, I asked the agent to change, and it added .build() to the return value to turn it to query value.

So it was not that the agent did not follow the plan in the implementation phase, it followed the plan, but I did not notice early enough the problem in the plan so I had to fix it in the implementation phase. 
So that was an important lesson to learn, to always make sure I understand everything about the plan the agent makes before implementing.
