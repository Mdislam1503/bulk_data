import psycopg2
import random
from datetime import datetime, timedelta
import time
import sys

print("=" * 60)
print("BULK DATA GENERATOR FOR YOUR a3 DATABASE")
print("=" * 60)

def connect_a3():
    """Connect to your a3 database"""
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="a3",           # YOUR DATABASE NAME
            user="postgres",         # Change if different
            password="098890",     # Your PostgreSQL password
            port="5432"
        )
        print("✅ Connected to 'a3' database successfully!")
        return conn
    except Exception as e:
        print(f"❌ ERROR connecting to database: {e}")
        print("\n🔧 TROUBLESHOOTING:")
        print("1. Is PostgreSQL running?")
        print("2. Does database 'a3' exist?")
        print("3. Is password correct? (Default: music123)")
        print("4. Check: psql -U postgres -d a3")
        return None

def generate_composers(conn, count=50000):
    """Generate 50,000+ composers"""
    print(f"\n🎼 GENERATING {count:,} COMPOSERS...")
    
    cur = conn.cursor()
    
    first_names = ['Johann', 'Wolfgang', 'Ludwig', 'Franz', 'Pyotr', 'Igor', 
                   'Claude', 'Richard', 'Giuseppe', 'Antonio', 'Frederic',
                   'Johannes', 'Gustav', 'Sergei', 'Dmitri', 'Franz Joseph',
                   'Georg Friedrich', 'Anton', 'Bedrich', 'Jean']
    
    last_names = ['Bach', 'Beethoven', 'Mozart', 'Chopin', 'Tchaikovsky', 
                  'Stravinsky', 'Debussy', 'Wagner', 'Verdi', 'Vivaldi',
                  'Brahms', 'Mahler', 'Rachmaninoff', 'Shostakovich',
                  'Handel', 'Schubert', 'Schumann', 'Liszt', 'Mendelssohn',
                  'Puccini', 'Sibelius', 'Bartok', 'Prokofiev', 'Satie']
    
    nationalities = ['German', 'Austrian', 'Italian', 'French', 'Russian', 
                     'American', 'British', 'Polish', 'Czech', 'Hungarian',
                     'Finnish', 'Spanish', 'Norwegian', 'Swedish', 'Danish']
    
    eras = ['Baroque', 'Classical', 'Romantic', 'Modern', 'Contemporary', 
            'Renaissance', 'Medieval', '20th Century', '21st Century']
    
    # Generate in batches (prevents memory issues)
    batch_size = 5000  # 5,000 records per batch
    total_inserted = 0
    start_time = time.time()
    
    for batch_num in range(0, count, batch_size):
        values = []
        current_batch = min(batch_size, count - batch_num)
        
        for i in range(current_batch):
            first = random.choice(first_names)
            last = random.choice(last_names)
            birth = random.randint(1400, 1980)
            death = None
            if random.random() > 0.3:  # 70% have death year
                death = random.randint(birth + 20, min(birth + 100, 2024))
            
            values.append((
                f"{first} {last}",
                last,
                first,
                birth,
                death,
                random.choice(nationalities),
                random.choice(eras)
            ))
        
        # Insert batch
        cur.executemany("""
            INSERT INTO Composers (name, lastName, firstName, birthYear, deathYear, nationality, era)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, values)
        
        conn.commit()
        total_inserted += current_batch
        
        # Show progress
        percent = (total_inserted / count) * 100
        elapsed = time.time() - start_time
        estimated = (elapsed / total_inserted) * (count - total_inserted) if total_inserted > 0 else 0
        
        print(f"  Progress: {total_inserted:,}/{count:,} ({percent:.1f}%) | "
              f"Elapsed: {elapsed:.0f}s | "
              f"ETA: {estimated:.0f}s")
    
    cur.close()
    print(f"✅ COMPOSERS: {total_inserted:,} records inserted")
    return total_inserted

def generate_tracks(conn, count=300000):
    """Generate 300,000+ tracks"""
    print(f"\n🎵 GENERATING {count:,} TRACKS...")
    
    cur = conn.cursor()
    
    # Get all composer IDs from database
    print("  Fetching composer IDs...")
    cur.execute("SELECT code FROM Composers")
    composer_ids = [row[0] for row in cur.fetchall()]
    
    if not composer_ids:
        print("❌ ERROR: No composers found! Run composers generation first.")
        return 0
    
    print(f"  Found {len(composer_ids):,} composers")
    
    # Track templates
    track_templates = [
        ("Symphony No. {}", 1, 45),
        ("Piano Sonata No. {}", 1, 32),
        ("Violin Concerto No. {}", 1, 12),
        ("String Quartet No. {}", 1, 28),
        ("Nocturne No. {}", 1, 21),
        ("Etude No. {}", 1, 36),
        ("Prelude No. {}", 1, 48),
        ("Fugue No. {}", 1, 24),
        ("Rhapsody No. {}", 1, 18),
        ("Ballade No. {}", 1, 15),
        ("Mazurka No. {}", 1, 68),
        ("Waltz No. {}", 1, 36),
        ("Impromptu No. {}", 1, 12),
        ("Scherzo No. {}", 1, 8),
        ("Bagatelle No. {}", 1, 15)
    ]
    
    keys = ['C major', 'A minor', 'G major', 'E minor', 'D major', 
            'B minor', 'F major', 'D minor', 'E-flat major', 'C-sharp minor',
            'F-sharp major', 'B-flat minor', 'A-flat major', 'G minor']
    
    tempos = ['Allegro', 'Adagio', 'Andante', 'Presto', 'Moderato',
              'Vivace', 'Largo', 'Grave', 'Prestissimo', 'Lento',
              'Allegretto', 'Andantino', 'Maestoso', 'Scherzando']
    
    # Generate in batches
    batch_size = 10000  # 10,000 records per batch
    total_inserted = 0
    start_time = time.time()
    
    for batch_num in range(0, count, batch_size):
        values = []
        current_batch = min(batch_size, count - batch_num)
        
        for i in range(current_batch):
            # Choose random template
            template = random.choice(track_templates)
            title = template[0].format(random.randint(template[1], template[2]))
            
            # Random composer
            composer = random.choice(composer_ids)
            
            # Random duration (2-60 minutes)
            minutes = random.randint(2, 60)
            seconds = random.randint(0, 59)
            duration = f"{minutes}:{seconds:02d}:00"
            
            # Other attributes
            key = random.choice(keys)
            opus = f"Op. {random.randint(1, 150)}"
            year = random.randint(1600, 2023)
            tempo = random.choice(tempos)
            
            values.append((
                title,
                composer,
                duration,
                key,
                opus,
                year,
                tempo
            ))
        
        # Insert batch
        try:
            cur.executemany("""
                INSERT INTO Tracks (title, composer, duration, keySignature, opus, yearComposed, tempo)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, values)
            
            conn.commit()
            total_inserted += current_batch
            
            # Show progress
            percent = (total_inserted / count) * 100
            elapsed = time.time() - start_time
            estimated = (elapsed / total_inserted) * (count - total_inserted) if total_inserted > 0 else 0
            
            print(f"  Progress: {total_inserted:,}/{count:,} ({percent:.1f}%) | "
                  f"Elapsed: {elapsed:.0f}s | "
                  f"ETA: {estimated:.0f}s")
            
        except Exception as e:
            print(f"❌ Batch error: {e}")
            conn.rollback()
    
    cur.close()
    print(f"✅ TRACKS: {total_inserted:,} records inserted")
    return total_inserted

def generate_musicians(conn, count=100000):
    """Generate 100,000+ musicians"""
    print(f"\n🎻 GENERATING {count:,} MUSICIANS...")
    
    cur = conn.cursor()
    
    first_names = ['John', 'Jane', 'Robert', 'Mary', 'Michael', 'Linda', 
                   'William', 'Elizabeth', 'David', 'Jennifer', 'Richard',
                   'Susan', 'Joseph', 'Maria', 'Thomas', 'Nancy', 'Charles',
                   'Karen', 'Christopher', 'Lisa', 'James', 'Patricia',
                   'Daniel', 'Jessica', 'Matthew', 'Sarah', 'Anthony', 'Emma']
    
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia',
                  'Miller', 'Davis', 'Rodriguez', 'Martinez', 'Hernandez',
                  'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor',
                  'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson',
                  'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis']
    
    instruments = ['Violin', 'Viola', 'Cello', 'Double Bass', 'Flute', 'Oboe',
                   'Clarinet', 'Bassoon', 'Trumpet', 'Trombone', 'French Horn',
                   'Tuba', 'Percussion', 'Harp', 'Piano', 'Conductor', 'Organ',
                   'Guitar', 'Saxophone', 'Voice']
    
    # Generate in batches
    batch_size = 5000
    total_inserted = 0
    start_time = time.time()
    
    for batch_num in range(0, count, batch_size):
        values = []
        current_batch = min(batch_size, count - batch_num)
        
        for i in range(current_batch):
            first = random.choice(first_names)
            last = random.choice(last_names)
            
            # Random birth date (18-70 years ago)
            birth_year = 2024 - random.randint(18, 70)
            birth_month = random.randint(1, 12)
            birth_day = random.randint(1, 28)
            birth_date = f"{birth_year}-{birth_month:02d}-{birth_day:02d}"
            
            nationality = random.choice(['USA', 'UK', 'Germany', 'France', 'Italy',
                                         'Japan', 'Russia', 'China', 'Korea', 'Australia',
                                         'Canada', 'Spain', 'Netherlands', 'Switzerland'])
            
            instrument = random.choice(instruments)
            
            values.append((
                last,
                first,
                birth_date,
                nationality,
                instrument
            ))
        
        # Insert batch
        cur.executemany("""
            INSERT INTO Musicians (lastName, firstName, birthDate, nationality, principal_instrument)
            VALUES (%s, %s, %s, %s, %s)
        """, values)
        
        conn.commit()
        total_inserted += current_batch
        
        # Show progress
        percent = (total_inserted / count) * 100
        elapsed = time.time() - start_time
        print(f"  Progress: {total_inserted:,}/{count:,} ({percent:.1f}%) | Time: {elapsed:.0f}s")
    
    cur.close()
    print(f"✅ MUSICIANS: {total_inserted:,} records inserted")
    return total_inserted

def generate_other_tables(conn):
    """Generate data for other tables"""
    print(f"\n📊 GENERATING DATA FOR OTHER TABLES...")
    
    cur = conn.cursor()
    
    # Generate Concerts (50,000)
    print("  Generating Concerts...")
    concert_titles = ['Classical Masterpieces', 'Romantic Era', 'Baroque Brilliance',
                      'Modern Music', 'Piano Recital', 'Chamber Music', 'Symphony Night',
                      'Opera Gala', 'Choral Festival', 'Jazz Classics']
    
    for i in range(1, 50001):
        title = f"{random.choice(concert_titles)} {i}"
        era = random.choice(['Classical', 'Romantic', 'Baroque', 'Modern', 'Contemporary'])
        
        cur.execute("""
            INSERT INTO Concerts (title, description, era)
            VALUES (%s, %s, %s)
        """, (title, f"Description for {title}", era))
        
        if i % 5000 == 0:
            conn.commit()
            print(f"    Concerts: {i:,}/50,000")
    
    conn.commit()
    print("✅ CONCERTS: 50,000 records inserted")
    
    # Generate Instruments (500)
    print("\n  Generating Instruments...")
    instruments = [
        ('Violin', 'String', 'Strings'),
        ('Viola', 'String', 'Strings'),
        ('Cello', 'String', 'Strings'),
        ('Double Bass', 'String', 'Strings'),
        ('Flute', 'Woodwind', 'Woodwinds'),
        ('Oboe', 'Woodwind', 'Woodwinds'),
        ('Clarinet', 'Woodwind', 'Woodwinds'),
        ('Bassoon', 'Woodwind', 'Woodwinds'),
        ('Trumpet', 'Brass', 'Brass'),
        ('Trombone', 'Brass', 'Brass'),
        ('French Horn', 'Brass', 'Brass'),
        ('Tuba', 'Brass', 'Brass'),
        ('Timpani', 'Percussion', 'Percussion'),
        ('Snare Drum', 'Percussion', 'Percussion'),
        ('Bass Drum', 'Percussion', 'Percussion'),
        ('Piano', 'Keyboard', 'Keyboard'),
        ('Organ', 'Keyboard', 'Keyboard'),
        ('Harp', 'String', 'Strings'),
        ('Guitar', 'String', 'Strings'),
        ('Saxophone', 'Woodwind', 'Woodwinds')
    ]
    
    for i in range(500):
        base_instrument = random.choice(instruments)
        name = f"{base_instrument[0]} #{i+1}"
        cur.execute("""
            INSERT INTO Instruments (name, instrumentType, family)
            VALUES (%s, %s, %s)
        """, (name, base_instrument[1], base_instrument[2]))
    
    conn.commit()
    print("✅ INSTRUMENTS: 500 records inserted")
    
    cur.close()

def verify_data(conn):
    """Verify all data was inserted correctly"""
    print(f"\n🔍 VERIFYING DATA...")
    
    cur = conn.cursor()
    
    tables = [
        ('Composers', 'SELECT COUNT(*) FROM Composers'),
        ('Tracks', 'SELECT COUNT(*) FROM Tracks'),
        ('Musicians', 'SELECT COUNT(*) FROM Musicians'),
        ('Concerts', 'SELECT COUNT(*) FROM Concerts'),
        ('Instruments', 'SELECT COUNT(*) FROM Instruments'),
        ('Orchestras', 'SELECT COUNT(*) FROM Orchestras'),
        ('Theaters', 'SELECT COUNT(*) FROM Theaters'),
        ('Events', 'SELECT COUNT(*) FROM Events'),
        ('Program', 'SELECT COUNT(*) FROM Program'),
        ('Membership', 'SELECT COUNT(*) FROM Membership')
    ]
    
    print("📊 TABLE COUNTS:")
    print("-" * 40)
    
    for table_name, query in tables:
        try:
            cur.execute(query)
            count = cur.fetchone()[0]
            print(f"  {table_name:15} {count:>10,}")
        except:
            print(f"  {table_name:15} {'Table not found':>10}")
    
    print("-" * 40)
    
    # Check foreign key relationships
    print("\n🔗 CHECKING FOREIGN KEYS:")
    
    # Check if tracks have valid composers
    cur.execute("""
        SELECT COUNT(*) as orphaned_tracks
        FROM Tracks t
        LEFT JOIN Composers c ON t.composer = c.code
        WHERE c.code IS NULL
    """)
    orphaned = cur.fetchone()[0]
    print(f"  Orphaned tracks (no composer): {orphaned}")
    
    cur.close()

def main():
    """Main function"""
    print("\n" + "="*60)
    print("STARTING BULK DATA GENERATION FOR ASSIGNMENT")
    print("="*60)
    
    # Connect to database
    conn = connect_a3()
    if not conn:
        return
    
    total_start = time.time()
    
    try:
        # Step 1: Generate Composers (50,000)
        composer_count = generate_composers(conn, 50000)
        
        # Step 2: Generate Tracks (300,000)
        track_count = generate_tracks(conn, 300000)
        
        # Step 3: Generate Musicians (100,000)
        musician_count = generate_musicians(conn, 100000)
        
        # Step 4: Generate other tables
        generate_other_tables(conn)
        
        # Step 5: Verify
        verify_data(conn)
        
        total_time = time.time() - total_start
        
        print("\n" + "="*60)
        print("✅ GENERATION COMPLETE!")
        print("="*60)
        print(f"Total time: {total_time:.2f} seconds")
        print(f"Total records generated: {composer_count + track_count + musician_count + 50000 + 500:,}")
        print("\n📁 Your a3 database now contains:")
        print(f"   • {composer_count:,} composers")
        print(f"   • {track_count:,} tracks")
        print(f"   • {musician_count:,} musicians")
        print(f"   • 50,000 concerts")
        print(f"   • 500 instruments")
        print(f"   • ...and more!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ ERROR during generation: {e}")
        import traceback
        traceback.print_exc()
        conn.rollback()
    finally:
        conn.close()
        print("\n🔒 Database connection closed.")

if __name__ == "__main__":
    main()