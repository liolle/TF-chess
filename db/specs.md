## Tables

#### Users 
- id 
- username
- elo
- gender
- birth_date
- email


#### matches
- id 
- tournament_id
- black_player
- white_player
- round
- result

**Notes**
- Matches can only appear in one tournaments (no need for an extra table)

- black and white player can't be the same player

- The result as to be 'black' | 'white' | 'draw' (allow for case insensitiveness) 

- round can't be negative

#### tournaments
- id
- name
- elo_requirement
- woman_only
- location
- capacity
- size
- round

**Notes**
- The capacity need to be stored as a int4range()
- The elo_requirement need to be stored as a int4range()

