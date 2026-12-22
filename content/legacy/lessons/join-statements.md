When you have a one-to-many relationship - say, a circus trainer has many animals - it's straightforward to select all of a trainer's animals. Here's some sample data:

``` prettyprint
 id | species | trainer_id
----+---------+-----------
  1 | tiger   | 1
  2 | lion    | 1
  3 | gorilla | 2

 id |     name      
----+-----------------
  1 | harry houdini
  2 | missy mysterious
```

If we want to get all of Harry's animals, we simply:

``` prettyprint
SELECT * FROM animals WHERE trainer_id = 1;
```

There's another way to get this data: with a **join** statement. A *join statement* is totally different from a *join table* - don't get them confused! Here's how it works:

``` prettyprint
SELECT * FROM
animals JOIN trainers ON (animals.trainer_id = trainers.id)
WHERE trainers.id = 1;
```

This honestly is more confusing than the first way, but I want you to take a moment to understand it so that when we get to a more complex example, you have this as a foundation. We're joining the `animals` and `trainers` tables together wherever the `trainer_id` column of the `animals` table is equal to the `id` column of the `trainers` table. Then, we're narrowing down to just the records where the `trainers` table has an ID of 1.

The join statement is used to simplify queries across multiple tables. Again, it has nothing inherently to do with join tables. But, as we're about to see, you can use it to *join tables* that include *a join table*.

So, let's move to a more meaningful example. The circus has grown, and an animal can have many trainers, and a trainer can work with many animals. The data now looks like this:

``` prettyprint
 id | species
----+--------
  1 | tiger  
  2 | lion   
  3 | gorilla

 id |     name      
----+-----------------
  1 | harry houdini
  2 | missy mysterious

 id | animal_id | trainer_id
----+-----------+-----------
  1 |         1 |          1
  2 |         2 |          1
  3 |         1 |          2
```

If we want to figure out who all of Harry's animals are without using a join, we have to go through two steps. First, we select all of the entries in the join table, `lessons`:

``` prettyprint
SELECT animal_id FROM lessons WHERE trainer_id = 1;
```

From this statement, we get the `animal_id`s 1 and 2 back. Now, we have to loop through each of these `animal_id`s and select the corresponding animal:

``` prettyprint
SELECT * FROM animals WHERE id = 1;
SELECT * FROM animals WHERE id = 2;
```

To do this more efficiently, we can use a 3-table join:

``` prettyprint
select animals.* from
trainers join lessons on (trainers.id = lessons.trainer_id)
         join animals on (lessons.animal_id = animals.id)
where trainers.id = 1;
```

Take a moment to digest this. It might be helpful to picture the tables left-to-right:

``` prettyprint
 id |     name              id | animal_id | trainer_id      id | species 
----+------------------    ----+-----------+------------    ----+-------- 
  1 | harry houdini          1 |         1 |          1       1 | tiger
  2 | missy mysterious       2 |         2 |          1       2 | lion
                             3 |         1 |          2       3 | gorilla
```

We're taking all of the trainers with ID 1, then joining all of the lessons to that trainer, and then joining all of the animals to those lessons, and finally selecting everything from those animals.
