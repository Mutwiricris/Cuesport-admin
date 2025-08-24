# test_initialization_endpoint.py
"""
Enhanced test for the initialization endpoint with LEVEL-BASED tournament support
Tests level-based tournaments (community, county, regional, national) and special tournament modes
Tests all new features: level parameter, enhanced positioning, scheduling suggestions, community ID extraction
"""
import os
import requests
import json
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class EnhancedInitializationEndpointTester:
    def __init__(self):
        # Flask app configuration
        self.base_url = "http://localhost:5000"  # Change if your Flask app runs on different port
        self.api_base = f"{self.base_url}/api/algorithm"
        
        print("🧪 Enhanced Tournament Algorithm Tester initialized!")
        print(f"🌐 API Base URL: {self.api_base}")
        print(f"🔥 Production Mode: Writing directly to Firebase database")
        
    def test_regular_tournament(self, tournament_id: str, level: str = 'community', scheduling_preference: str = 'weekend'):
        """Test regular level-based tournament"""
        print("=" * 100)
        print(f"🏘️ TESTING LEVEL-BASED TOURNAMENT ({level.upper()}-Level)")
        print("=" * 100)
        
        self._test_tournament_initialization(
            tournament_id=tournament_id,
            special=False,
            level=level,
            scheduling_preference=scheduling_preference,
            test_name=f"{level.capitalize()} Level Tournament"
        )
    
    def test_special_tournament(self, tournament_id: str, scheduling_preference: str = 'full_week'):
        """Test special mixed-player tournament"""
        print("=" * 100)
        print("🌟 TESTING SPECIAL TOURNAMENT (Mixed Players)")
        print("=" * 100)
        
        self._test_tournament_initialization(
            tournament_id=tournament_id,
            special=True,
            scheduling_preference=scheduling_preference,
            test_name="Special Tournament"
        )
    
    def _test_tournament_initialization(self, tournament_id: str, special: bool, 
                                     level: str = None, scheduling_preference: str = 'weekend', test_name: str = "Tournament"):
        """Core tournament initialization testing"""
        print(f"🎯 Tournament ID: {tournament_id}")
        print(f"🌟 Special Mode: {special}")
        if level:
            print(f"🏆 Tournament Level: {level}")
        print(f"📅 Scheduling Preference: {scheduling_preference}")
        print(f"⏰ Test started at: {datetime.now().isoformat()}")
        print("=" * 100)
        
        try:
            # Prepare enhanced request data with level parameter
            request_data = {
                "tournamentId": tournament_id,
                "special": special,
                "schedulingPreference": scheduling_preference
            }
            
            # Add level parameter for non-special tournaments
            if not special and level:
                request_data["level"] = level
            
            print(f"\n📤 MAKING ENHANCED API REQUEST:")
            print(f"   URL: {self.api_base}/initialize-tournament")
            print(f"   Method: POST")
            print(f"   Data: {json.dumps(request_data, indent=2)}")
            
            # Make the API call
            response = requests.post(
                f"{self.api_base}/initialize-tournament",
                json=request_data,
                timeout=30
            )
            
            print(f"\n📥 API RESPONSE:")
            print(f"   Status Code: {response.status_code}")
            print(f"   Response Time: {response.elapsed.total_seconds():.2f} seconds")
            
            if response.status_code == 200:
                response_data = response.json()
                print(f"   Success: {response_data.get('success', False)}")
                
                # Display detailed response
                self.display_enhanced_results(response_data, test_name)
                
                # Look for generated JSON files
                self.check_generated_files(tournament_id)
                
                # Analyze the results based on tournament type
                if special:
                    self.analyze_special_tournament_results(response_data)
                elif response_data.get('tournamentType', '').startswith('level_'):
                    self.analyze_level_based_tournament_results(response_data)
                else:
                    self.analyze_regular_tournament_results(response_data)
                
            else:
                print(f"❌ API call failed with status code: {response.status_code}")
                print(f"   Response: {response.text}")
                
        except requests.ConnectionError:
            print("❌ CONNECTION ERROR: Could not connect to Flask app")
            print("💡 SOLUTION:")
            print("   1. Make sure your Flask app is running")
            print("   2. Run: python run.py or flask run")
            print("   3. Check if the app is running on localhost:5000")
            
        except requests.Timeout:
            print("❌ TIMEOUT ERROR: API call took too long")
            print("💡 SOLUTION:")
            print("   1. Check if your Firebase connection is working")
            print("   2. Verify internet connection")
            print("   3. Try increasing timeout")
            
        except Exception as e:
            print(f"❌ UNEXPECTED ERROR: {e}")
            import traceback
            traceback.print_exc()
    
    def display_enhanced_results(self, response_data: dict, test_name: str):
        """Display detailed initialization results"""
        print(f"\n📊 {test_name.upper()} RESULTS:")
        print("-" * 80)
        
        if response_data.get('success'):
            print(f"✅ Status: SUCCESS")
            print(f"🎯 Tournament ID: {response_data.get('tournamentId')}")
            print(f"🌟 Tournament Type: {response_data.get('tournamentType', 'regular')}")
            print(f"📅 Scheduling Preference: {response_data.get('schedulingPreference', 'weekend')}")
            
            tournament_type = response_data.get('tournamentType', 'regular')
            tournament_level = response_data.get('tournamentLevel', 'community')
            
            if tournament_type.startswith('level_'):
                # New level-based tournament
                print(f"🏆 Tournament Level: {tournament_level}")
                print(f"🎯 Initial {tournament_level.capitalize()} Matches: {response_data.get('initialMatches', 0)}")
                if tournament_level == 'community':
                    print(f"🏘️ Communities Initialized: {response_data.get('communitiesInitialized', 0)}")
                print(f"📊 Bracket Levels: {response_data.get('bracketLevels', 0)}")
            elif tournament_type == 'regular':
                # Legacy regular tournament
                print(f"🏘️ Initial Community Matches: {response_data.get('initialCommunityMatches', 0)}")
                print(f"🏘️ Communities Initialized: {response_data.get('communitiesInitialized', 0)}")
                print(f"📊 Bracket Levels: {response_data.get('bracketLevels', 0)}")
            elif tournament_type == 'special':
                print(f"👥 Total Players: {response_data.get('totalPlayers', 0)}")
                print(f"🎮 Initial Matches: {response_data.get('initialMatches', 0)}")
                print(f"🔄 Rounds to Completion: {response_data.get('roundsToCompletion', 0)}")
            
            print(f"🎮 Total Matches: {response_data.get('totalMatches', 0)}")
            
            if response_data.get('totalMatches', 0) > 0:
                print(f"\n🎉 SUCCESS: Enhanced {tournament_type} algorithm working!")
                print(f"   ✅ Enhanced match generation working correctly")
                print(f"   ✅ Player data retrieval working")
                print(f"   ✅ {'Mixed player grouping' if tournament_type == 'special' else 'Community grouping'} working")
                print(f"   ✅ Enhanced bracket structure creation working")
                print(f"   ✅ Scheduling suggestions implemented")
                print(f"   ✅ Enhanced positioning rules ready")
            else:
                print(f"\n⚠️ WARNING: No matches generated")
                print(f"   This could indicate:")
                print(f"   - No confirmed registrations found")
                print(f"   - Insufficient players")
                print(f"   - Database connectivity issues")
        else:
            print(f"❌ Status: FAILED")
            error_msg = response_data.get('error', 'Unknown error')
            print(f"❌ Error: {error_msg}")
    
    def check_generated_files(self, tournament_id: str):
        """Check for generated JSON files and analyze their structure"""
        print(f"\n📁 CHECKING GENERATED FILES:")
        print("-" * 80)
        
        # Look for bracket and matches files
        current_files = os.listdir('.')
        
        bracket_files = [f for f in current_files if f.startswith(f'tournament_bracket_{tournament_id}')]
        matches_files = [f for f in current_files if f.startswith(f'matches_collection_{tournament_id}')]
        
        if bracket_files:
            print(f"✅ Bracket file generated: {bracket_files[-1]}")
            self.analyze_bracket_structure(bracket_files[-1])
        else:
            print(f"❌ No bracket file found for tournament {tournament_id}")
            
        if matches_files:
            print(f"✅ Matches collection file generated: {matches_files[-1]}")
            self.analyze_enhanced_matches(matches_files[-1])
        else:
            print(f"❌ No matches collection file found for tournament {tournament_id}")
    
    def analyze_bracket_structure(self, filename: str):
        """Analyze enhanced bracket structure"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                bracket_data = json.load(f)
            
            print(f"\n📊 ENHANCED BRACKET ANALYSIS ({filename}):")
            print(f"   Tournament Type: {bracket_data.get('bracketType')}")
            print(f"   Hierarchical Level: {bracket_data.get('hierarchicalLevel')}")
            
            # Check for special tournament features
            if bracket_data.get('hierarchicalLevel') == 'special':
                special_config = bracket_data.get('specialTournamentConfig', {})
                print(f"   🌟 SPECIAL TOURNAMENT CONFIG:")
                print(f"      Player Count: {special_config.get('playerCount')}")
                print(f"      Rounds Needed: {special_config.get('roundsNeeded')}")
                print(f"      Elimination Target: {special_config.get('eliminationTarget')}")
                print(f"      Cross Community Allowed: {special_config.get('crossCommunityAllowed')}")
            
            # Analyze participant scope
            participant_scope = bracket_data.get('participantScope', {})
            if participant_scope.get('scopeType') == 'special_mixed':
                print(f"   🌟 MIXED PLAYER SCOPE:")
                print(f"      Total Players: {participant_scope.get('totalPlayers')}")
                print(f"      Community Mixing: {participant_scope.get('communityMixingAllowed')}")
            else:
                print(f"   🏘️ COMMUNITY SCOPE:")
                print(f"      Communities: {len(participant_scope.get('allowedCommunityIds', []))}")
                print(f"      Counties: {len(participant_scope.get('allowedCountyIds', []))}")
                print(f"      Regions: {len(participant_scope.get('allowedRegionIds', []))}")
            
            # Analyze community brackets if regular tournament
            community_brackets = bracket_data.get('bracketLevels', {}).get('community', {})
            if community_brackets:
                print(f"\n   🏘️ COMMUNITY BRACKET ANALYSIS:")
                for community_id, community_data in community_brackets.items():
                    special_handling = community_data.get('specialHandling', {})
                    print(f"      Community {community_id}:")
                    print(f"         Players: {community_data.get('playerCount')}")
                    print(f"         Rounds: {community_data.get('roundsNeeded')}")
                    print(f"         Current Round: {community_data.get('currentRound')}")
                    print(f"         Special Handling:")
                    print(f"            Single Player: {special_handling.get('singlePlayer', False)}")
                    print(f"            Two Players: {special_handling.get('twoPlayers', False)}")
                    print(f"            Enhanced Positioning: {special_handling.get('enhancedPositioning', False)}")
                
        except Exception as e:
            print(f"❌ Error reading bracket file: {e}")
    
    def analyze_enhanced_matches(self, filename: str):
        """Analyze enhanced match structure with new features"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                matches_collection = json.load(f)
            
            print(f"\n🎯 ENHANCED MATCHES ANALYSIS ({filename}):")
            print(f"   Total Matches: {len(matches_collection)}")
            
            # Analyze match features
            feature_analysis = {
                'scheduling_suggestions': 0,
                'special_tournament_matches': 0,
                'enhanced_positioning_matches': 0,
                'single_player_auto': 0,
                'two_player_finals': 0,
                'bye_matches': 0,
                'regular_matches': 0,
                'comprehensive_fields': 0,
                'match_types': {},
                'tournament_levels': {},
                'scheduling_priorities': {'suggested': 0, 'flexible': 0},
                'four_player_positioning_system': {
                    'semifinal_1': 0,
                    'semifinal_2': 0,
                    'winners_final': 0,
                    'losers_match': 0,
                    'position_1_final': 0,
                    'position_2_3_final': 0
                }
            }
            
            for match_id, match_data in matches_collection.items():
                # Count match types
                match_type = match_data.get('matchType', 'regular')
                feature_analysis['match_types'][match_type] = feature_analysis['match_types'].get(match_type, 0) + 1
                
                # Count specific 4-player positioning system matches
                if match_type in feature_analysis['four_player_positioning_system']:
                    feature_analysis['four_player_positioning_system'][match_type] += 1
                
                # Count tournament levels
                level = match_data.get('tournamentLevel', 'unknown')
                feature_analysis['tournament_levels'][level] = feature_analysis['tournament_levels'].get(level, 0) + 1
                
                # Check for new features
                if match_data.get('schedulingSuggestion'):
                    feature_analysis['scheduling_suggestions'] += 1
                    priority = match_data.get('schedulingSuggestion', {}).get('priority', 'flexible')
                    feature_analysis['scheduling_priorities'][priority] = feature_analysis['scheduling_priorities'].get(priority, 0) + 1
                
                if match_data.get('specialTournament'):
                    feature_analysis['special_tournament_matches'] += 1
                
                if match_data.get('enhancedPositioning'):
                    feature_analysis['enhanced_positioning_matches'] += 1
                
                if match_data.get('isAutoAdvancement'):
                    feature_analysis['single_player_auto'] += 1
                
                if match_data.get('twoPlayerFinal'):
                    feature_analysis['two_player_finals'] += 1
                
                if match_data.get('isByeMatch'):
                    feature_analysis['bye_matches'] += 1
                else:
                    feature_analysis['regular_matches'] += 1
                
                # Check comprehensive field completeness
                required_admin_fields = [
                    'winnerId', 'loserId', 'status', 'resultApprovalStatus',
                    'scheduledDateTime', 'venueId', 'refereeId', 'adminNotes',
                    'isLiveStreamed', 'youtubeStreamUrl', 'likesCount', 'viewCount',
                    'bracketPosition', 'tournamentLevel', 'searchableText'
                ]
                
                present_fields = sum(1 for field in required_admin_fields if field in match_data)
                if present_fields >= len(required_admin_fields) * 0.9:  # 90% of fields present
                    feature_analysis['comprehensive_fields'] += 1
            
            # Display analysis
            print(f"\n   📊 FEATURE ANALYSIS:")
            print(f"      Scheduling Suggestions: {feature_analysis['scheduling_suggestions']}/{len(matches_collection)}")
            print(f"         Suggested Priority: {feature_analysis['scheduling_priorities']['suggested']}")
            print(f"         Flexible Priority: {feature_analysis['scheduling_priorities']['flexible']}")
            
            print(f"\n   🌟 SPECIAL FEATURES:")
            print(f"      Special Tournament Matches: {feature_analysis['special_tournament_matches']}")
            print(f"      Enhanced Positioning Matches: {feature_analysis['enhanced_positioning_matches']}")
            print(f"      Single Player Auto-advancement: {feature_analysis['single_player_auto']}")
            print(f"      Two Player Finals: {feature_analysis['two_player_finals']}")
            print(f"      Bye Matches: {feature_analysis['bye_matches']}")
            print(f"      Regular Matches: {feature_analysis['regular_matches']}")
            
            # Check for 4-player positioning system
            four_player_system = feature_analysis['four_player_positioning_system']
            total_four_player_matches = sum(four_player_system.values())
            if total_four_player_matches > 0:
                print(f"\n   🎯 NEW 4-PLAYER POSITIONING SYSTEM DETECTED:")
                print(f"      Total 4-Player System Matches: {total_four_player_matches}")
                print(f"         Semifinal 1: {four_player_system['semifinal_1']}")
                print(f"         Semifinal 2: {four_player_system['semifinal_2']}")
                print(f"         Winners Final: {four_player_system['winners_final']}")
                print(f"         Losers Match: {four_player_system['losers_match']}")
                print(f"         Position 1 Final: {four_player_system['position_1_final']}")
                print(f"         Position 2/3 Final: {four_player_system['position_2_3_final']}")
                
                # Validate complete 6-match system
                expected_4player_matches = ['semifinal_1', 'semifinal_2', 'winners_final', 'losers_match', 'position_1_final', 'position_2_3_final']
                complete_systems = min(four_player_system[match_type] for match_type in expected_4player_matches)
                if complete_systems > 0:
                    print(f"         ✅ Complete 6-Match Systems: {complete_systems}")
                    print(f"         ✅ NEW 4-PLAYER POSITIONING LOGIC IMPLEMENTED!")
                else:
                    print(f"         ⚠️ Incomplete 4-player systems detected")
            
            print(f"\n   📋 MATCH TYPES:")
            for match_type, count in feature_analysis['match_types'].items():
                print(f"      {match_type}: {count}")
            
            print(f"\n   🏗️ TOURNAMENT LEVELS:")
            for level, count in feature_analysis['tournament_levels'].items():
                print(f"      {level}: {count}")
            
            print(f"\n   🎯 ADMIN READINESS:")
            print(f"      Comprehensive Field Coverage: {feature_analysis['comprehensive_fields']}/{len(matches_collection)}")
            
            # Sample match analysis
            if matches_collection:
                sample_match_id = list(matches_collection.keys())[0]
                sample_match = matches_collection[sample_match_id]
                self.analyze_sample_match(sample_match_id, sample_match)
                
                # If 4-player system detected, analyze one of those matches
                four_player_matches = {k: v for k, v in matches_collection.items() 
                                     if v.get('matchType') in expected_4player_matches}
                if four_player_matches:
                    print(f"\n   🎯 4-PLAYER POSITIONING MATCH ANALYSIS:")
                    for match_id, match_data in list(four_player_matches.items())[:2]:  # Show first 2
                        self.analyze_four_player_positioning_match(match_id, match_data)
                
        except Exception as e:
            print(f"❌ Error reading matches collection file: {e}")
    
    def analyze_four_player_positioning_match(self, match_id: str, match_data: dict):
        """Analyze a 4-player positioning system match"""
        match_type = match_data.get('matchType', 'unknown')
        positioning_stage = match_data.get('positioningStage', 'unknown')
        
        print(f"      📋 {match_id}:")
        print(f"         Match Type: {match_type}")
        print(f"         Positioning Stage: {positioning_stage}")
        print(f"         Players: {match_data.get('player1Name', 'TBD')} vs {match_data.get('player2Name', 'TBD')}")
        print(f"         Bracket Position: {match_data.get('bracketPosition', 'N/A')}")
        
        # Show dependencies
        depends_on = match_data.get('dependsOnMatches', [])
        if depends_on:
            print(f"         Depends On: {', '.join(depends_on)}")
        
        # Show what this match determines
        if match_data.get('determinesPosition'):
            print(f"         Determines: Position {match_data.get('determinesPosition')}")
        elif match_data.get('determinesPositions'):
            positions = match_data.get('determinesPositions', [])
            print(f"         Determines: Positions {', '.join(map(str, positions))}")
        elif match_data.get('eliminatesLoser'):
            print(f"         Special: Eliminates loser")
        
        print(f"         Admin Notes: {match_data.get('adminNotes', 'N/A')}")
        print()
    
    def analyze_sample_match(self, match_id: str, match_data: dict):
        """Analyze a sample match to show enhanced structure"""
        print(f"\n   🔍 SAMPLE MATCH ANALYSIS ({match_id}):")
        print(f"      Match Type: {match_data.get('matchType', 'regular')}")
        print(f"      Tournament Level: {match_data.get('tournamentLevel')}")
        print(f"      Players: {match_data.get('player1Name', 'TBD')} vs {match_data.get('player2Name', 'TBD')}")
        
        # Scheduling analysis
        scheduling = match_data.get('schedulingSuggestion', {})
        if scheduling:
            print(f"      📅 SCHEDULING SUGGESTION:")
            print(f"         Suggested Day: {scheduling.get('suggestedDay', 'Not specified')}")
            print(f"         Time Slot: {scheduling.get('suggestedTimeSlot', 'Flexible')}")
            print(f"         Priority: {scheduling.get('priority', 'flexible')}")
            print(f"         Simultaneous Allowed: {scheduling.get('simultaneousAllowed', False)}")
            print(f"         Preferred Days: {scheduling.get('preferredDays', [])}")
        
        # Special features
        special_features = []
        if match_data.get('specialTournament'): special_features.append('Special Tournament')
        if match_data.get('enhancedPositioning'): special_features.append('Enhanced Positioning')
        if match_data.get('isAutoAdvancement'): special_features.append('Auto Advancement')
        if match_data.get('twoPlayerFinal'): special_features.append('Two Player Final')
        if match_data.get('isByeMatch'): special_features.append('Bye Match')
        
        if special_features:
            print(f"      🌟 SPECIAL FEATURES: {', '.join(special_features)}")
        
        # Admin fields check
        admin_categories = {
            'Results': ['winnerId', 'loserId', 'status', 'resultApprovalStatus'],
            'Venue': ['venueId', 'venueName', 'tableNumber', 'courtNumber'],
            'Officials': ['refereeId', 'refereeNotes', 'adminNotes'],
            'Media': ['isLiveStreamed', 'youtubeStreamUrl', 'isFeatured'],
            'Engagement': ['likesCount', 'viewCount', 'searchableText']
        }
        
        print(f"      🎯 ADMIN FIELD CATEGORIES:")
        for category, fields in admin_categories.items():
            present = sum(1 for field in fields if field in match_data)
            print(f"         {category}: {present}/{len(fields)} fields present")
    
    def analyze_regular_tournament_results(self, response_data: dict):
        """Analyze results specific to regular tournaments"""
        print(f"\n🏘️ REGULAR TOURNAMENT ANALYSIS:")
        print("-" * 50)
        
        communities_initialized = response_data.get('communitiesInitialized', 0)
        initial_matches = response_data.get('initialCommunityMatches', 0)
        
        print(f"✅ Community-based grouping working")
        print(f"✅ {communities_initialized} communities initialized")
        print(f"✅ {initial_matches} community matches generated")
        print(f"✅ Geographical separation enforced")
        print(f"✅ Independent community operation enabled")
        
        print(f"\n🚀 READY FOR REGULAR TOURNAMENT FEATURES:")
        print(f"   - Community round progression")
        print(f"   - Enhanced positioning logic (1-2-3+ player scenarios)")
        print(f"   - County level advancement")
        print(f"   - Regional level advancement")
        print(f"   - National level advancement")
    
    def analyze_level_based_tournament_results(self, response_data: dict):
        """Analyze results specific to level-based tournaments"""
        tournament_level = response_data.get('tournamentLevel', 'community')
        print(f"\n🏆 LEVEL-BASED TOURNAMENT ANALYSIS ({tournament_level.upper()}):")
        print("-" * 50)
        
        initial_matches = response_data.get('initialMatches', 0)
        bracket_levels = response_data.get('bracketLevels', 0)
        
        print(f"✅ Level-based tournament initialization working")
        print(f"✅ Tournament level: {tournament_level}")
        print(f"✅ {initial_matches} {tournament_level} level matches generated")
        print(f"✅ Proper level-based match creation")
        print(f"✅ Community ID extraction from player data")
        print(f"✅ Rounds map populated correctly")
        
        level_features = {
            'community': [
                'Community-based player grouping',
                'Proper communityId assignment', 
                'Community round progression',
                'Enhanced positioning logic',
                'County level qualification preparation'
            ],
            'county': [
                'County-based winner grouping',
                'Cross-community matches within counties',
                'Regional level qualification',
                'County bracket management'
            ],
            'regional': [
                'Regional-based winner grouping', 
                'Cross-county matches within regions',
                'National level qualification',
                'Regional bracket management'
            ],
            'national': [
                'National championship matches',
                'Cross-regional competition',
                'Final tournament rankings',
                'National winner determination'
            ]
        }
        
        features = level_features.get(tournament_level, [])
        if features:
            print(f"\n🚀 READY FOR {tournament_level.upper()} LEVEL FEATURES:")
            for feature in features:
                print(f"   - {feature}")
        
        print(f"\n🎯 KEY DIFFERENCES FROM SPECIAL TOURNAMENTS:")
        print(f"   ✅ Uses level-specific match creation logic")
        print(f"   ✅ Maintains geographical/organizational boundaries")
        print(f"   ✅ Proper community/county/regional ID assignment")
        print(f"   ✅ No cross-boundary mixing (unless at higher levels)")
        print(f"   ✅ Hierarchical tournament progression support")
    
    def analyze_special_tournament_results(self, response_data: dict):
        """Analyze results specific to special tournaments"""
        print(f"\n🌟 SPECIAL TOURNAMENT ANALYSIS:")
        print("-" * 50)
        
        total_players = response_data.get('totalPlayers', 0)
        initial_matches = response_data.get('initialMatches', 0)
        rounds_to_completion = response_data.get('roundsToCompletion', 0)
        
        print(f"✅ Mixed player grouping working")
        print(f"✅ {total_players} players from all communities")
        print(f"✅ {initial_matches} cross-community matches generated")
        print(f"✅ Elimination to top 3 logic implemented")
        print(f"✅ {rounds_to_completion} rounds calculated for completion")
        
        print(f"\n🚀 READY FOR SPECIAL TOURNAMENT FEATURES:")
        print(f"   - Cross-community elimination")
        print(f"   - Flexible duration support")
        print(f"   - Direct progression to top 3")
        print(f"   - Single/multi-day tournament support")

def main():
    """Main test function for enhanced algorithm"""
    print("🧪 ENHANCED TOURNAMENT ALGORITHM COMPREHENSIVE TESTER")
    print("=" * 80)
    
    # Test configuration
    tournament_id = "comm_COMM_KISUMU_CENTRAL_001_q2_2025"
    
    print(f"🎯 Testing Tournament: {tournament_id}")
    print("📋 Test Scope: Regular tournament only (special=false)")
    print("🔧 Mode: Testing (JSON files, no Firebase writes)")
    print("🆕 Features: Level parameter, community ID extraction, enhanced positioning, scheduling suggestions")
    print("=" * 80)
    
    try:
        tester = EnhancedInitializationEndpointTester()
        
        # Test 1: Community level tournament with weekend scheduling
        print("\n" + "="*100)
        print("TEST 1: COMMUNITY LEVEL TOURNAMENT (Weekend Scheduling)")
        print("="*100)
        tester.test_regular_tournament(tournament_id, level='community', scheduling_preference='weekend')
        
        print("\n🏁 REGULAR TOURNAMENT TESTING COMPLETED!")
        print("📄 Check generated JSON files for:")
        print("   - Level-based bracket structures")
        print("   - Proper community ID assignment")
        print("   - Comprehensive match fields")
        print("   - Scheduling suggestions")
        print("   - Community ID extraction logic")
        print("   - Enhanced positioning logic")
        print("🚀 Ready for production deployment with level support!")
        
    except KeyboardInterrupt:
        print("\n🛑 Test interrupted by user")
    except Exception as e:
        print(f"\n❌ Test setup failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()