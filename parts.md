## What to learn

### Block+ Concept	Exercise
#### Subsection 1.1
- Publisher, subscriber, channel
- One publisher and one subscriber printing messages
#### Subsection 1.2
- Fan-out
- Three subscribers on one channel all get every message
#### Subsection 1.3
- No durability
- Publish while nobody is listening, and the message is gone
#### Subsection 2.1
- Durable log
- Same flow with Redis Streams (XADD, XREAD)
#### Subsection 2.2
- Consumer groups
- Two workers in one group split the messages
#### Subsection 2.1
- Ack and redelivery
- Kill a worker before it acks and watch the message come back
#### Subsection 3.1
- Idempotent consumer
- Process a redelivered message twice without double effect
#### Subsection 3.2
- Retries and dead-letter
- After N failures, move the message to a separate stream
#### Subsection 3.3
- Request/reply
- Correlation id, the pattern we sketched for the gRPC repo