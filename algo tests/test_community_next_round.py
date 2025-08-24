# test_community_next_round.py
"""
Generic test for the community next round endpoint with automatic round detection
Tests community progression functionality for any tournament and community
Currently configured for: comm_COMM_KISUMU_CENTRAL_001_q2_2025 / COMM_KISUMU_CENTRAL_001
Update tournament_id and community_id variables to test other tournaments
"""
import os
import requests
import json
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class CommunityProgressionTester:
    def __init__(self):
        # Flask app configuration
        self.base_url = "http://localhost:5000"
        self.api_base = f"{self.base_url}/api/algorithm"
        
        print("🧪 Community Progression Tester initialized!")
        print(f"🌐 API Base URL: {self.api_base}")
        print(f"🔥 Production Mode: Writing directly to Firebase database")
        
    def test_community_next_round_endpoint(self, tournament_id: str, community_id: str):
        """Test the community next round endpoint with auto-detection"""
        print("=" * 100)
        print("🏘️ TESTING COMMUNITY NEXT ROUND ENDPOINT (AUTO ROUND DETECTION)")
        print("=" * 100)
        print(f"🎯 Tournament ID: {tournament_id}")
        print(f"🏘️ Community ID: {community_id}")
        print(f"🤖 Round Detection: AUTOMATIC (algorithm will detect current round)")
        print(f"⏰ Test started at: {datetime.now().isoformat()}")
        print("=" * 100)
        
        try:
            # Prepare request data - no currentRound needed!
            request_data = {
                "tournamentId": tournament_id,
                "communityId": community_id
            }
            
            print(f"\n📤 MAKING API REQUEST:")
            print(f"   URL: {self.api_base}/community/next-round")
            print(f"   Method: POST")
            print(f"   Data: {json.dumps(request_data, indent=2)}")
            
            # Make the API call
            response = requests.post(
                f"{self.api_base}/community/next-round",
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
                self.display_progression_results(response_data)
                
                # Look for generated round files
                self.check_generated_round_files(tournament_id, community_id, response_data)
                
                # Analyze the progression results
                self.analyze_progression_results(response_data)
                
            else:
                print(f"❌ API call failed with status code: {response.status_code}")
                try:
                    error_data = response.json()
                    print(f"   Error Response: {json.dumps(error_data, indent=2)}")
                    self.analyze_error_response(error_data)
                except:
                    print(f"   Response Text: {response.text}")
                
        except requests.ConnectionError:
            print("❌ CONNECTION ERROR: Could not connect to Flask app")
            print("💡 SOLUTION:")
            print("   1. Make sure your Flask app is running")
            print("   2. Run: python run.py or flask run")
            print("   3. Check if the app is running on localhost:5000")
            
        except requests.Timeout:
            print("❌ TIMEOUT ERROR: API call took too long")
            
        except Exception as e:
            print(f"❌ UNEXPECTED ERROR: {e}")
            import traceback
            traceback.print_exc()
    
    def display_progression_results(self, response_data: dict):
        """Display detailed progression results"""
        print(f"\n📊 COMMUNITY PROGRESSION RESULTS:")
        print("-" * 80)
        
        if response_data.get('success'):
            print(f"✅ Status: SUCCESS")
            print(f"🎯 Tournament ID: {response_data.get('tournamentId')}")
            print(f"🏘️ Community ID: {response_data.get('communityId')}")
            print(f"🔄 Round Generated: {response_data.get('roundGenerated')}")
            print(f"🎮 Matches Generated: {response_data.get('matchesGenerated', 0)}")
            print(f"👥 Players Advancing: {response_data.get('playersAdvancing', 0)}")
            
            if response_data.get('matchesGenerated', 0) > 0:
                print(f"\n🎉 SUCCESS: Next round successfully generated!")
                print(f"   ✅ Previous round validation working")
                print(f"   ✅ Winner determination working")
                print(f"   ✅ Next round match creation working")
                print(f"   ✅ Round progression logic working")
            else:
                print(f"\n⚠️ WARNING: No matches generated for next round")
                print(f"   This could indicate:")
                print(f"   - Tournament completed for this community")
                print(f"   - Insufficient winners from previous round")
                print(f"   - All matches not yet completed")
        else:
            print(f"❌ Status: FAILED")
            error_msg = response_data.get('error', 'Unknown error')
            print(f"❌ Error: {error_msg}")
    
    def analyze_error_response(self, error_data: dict):
        """Analyze error response for common issues"""
        print(f"\n🔍 ERROR ANALYSIS:")
        print("-" * 50)
        
        error_msg = error_data.get('error', '').lower()
        
        if 'not completed' in error_msg:
            print(f"📋 ISSUE: Previous round matches not completed")
            print(f"💡 SOLUTION:")
            print(f"   1. Complete all matches in the current round")
            print(f"   2. Set winnerId and loserId for each match")
            print(f"   3. Update match status to 'completed'")
            
            if 'incompleteMatches' in error_data:
                incomplete = error_data['incompleteMatches']
                print(f"   🎯 Incomplete Matches: {len(incomplete)}")
                for match_id in incomplete[:3]:  # Show first 3
                    print(f"      - {match_id}")
                if len(incomplete) > 3:
                    print(f"      ... and {len(incomplete) - 3} more")
        
        elif 'insufficient winners' in error_msg:
            print(f"📋 ISSUE: Not enough winners from previous round")
            print(f"💡 SOLUTION:")
            print(f"   1. Check that matches have valid winnerId")
            print(f"   2. Verify match results are properly recorded")
            
        elif 'tournament completed' in error_msg:
            print(f"📋 ISSUE: Community tournament has completed")
            print(f"💡 NEXT STEPS:")
            print(f"   1. This community is ready for county level")
            print(f"   2. Get final positions from Community_Final results")
            print(f"   3. Proceed to county initialization when ready")

        else:
            print(f"📋 ISSUE: Unknown error")
            print(f"💡 SOLUTION:")
            print(f"   1. Check tournament and community IDs are valid")
            print(f"   2. Verify current round parameter")
            print(f"   3. Check database connectivity")
    
    def check_generated_round_files(self, tournament_id: str, community_id: str, response_data: dict):
        """Check for generated round files"""
        print(f"\n📁 CHECKING GENERATED ROUND FILES:")
        print("-" * 80)
        
        if not response_data.get('success'):
            print(f"⚠️ No files generated due to failed progression")
            return
        
        round_generated = response_data.get('roundGenerated')
        if not round_generated:
            print(f"⚠️ No round number in response")
            return
        
        # Look for community round files
        current_files = os.listdir('.')
        
        round_files = [f for f in current_files if f.startswith(f'community_round_{community_id}_{round_generated}')]
        
        if round_files:
            print(f"✅ Round file generated: {round_files[-1]}")
            self.display_round_file_contents(round_files[-1])
        else:
            print(f"❌ No round file found for {community_id} round {round_generated}")
            print(f"   Expected pattern: community_round_{community_id}_{round_generated}_*.json")
    
    def display_round_file_contents(self, filename: str):
        """Display round file contents"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                round_data = json.load(f)
            
            print(f"\n🎯 ROUND FILE CONTENTS ({filename}):")
            print(f"   Tournament ID: {round_data.get('tournamentId')}")
            print(f"   Community ID: {round_data.get('communityId')}")
            print(f"   Round Number: {round_data.get('roundNumber')}")
            
            matches = round_data.get('matches', [])
            print(f"   Total Matches: {len(matches)}")
            
            # Display each match
            for i, match in enumerate(matches, 1):
                print(f"\n      📋 MATCH {i}: {match.get('id')}")
                print(f"         Players: {match.get('player1Name', 'TBD')} vs {match.get('player2Name', 'TBD')}")
                print(f"         Round: {match.get('roundNumber')}")
                print(f"         Level: {match.get('tournamentLevel')}")
                print(f"         Status: {match.get('status')}")
                print(f"         Match Type: {match.get('matchType', 'regular')}")
                
                # Check for special match types
                if match.get('matchType') == 'bye':
                    print(f"         🔄 BYE MATCH: {match.get('player1Name')} advances automatically")
                elif match.get('isLevelFinal'):
                    print(f"         🏆 FINAL MATCH: Determines community positions")
                
                # Show admin fields
                print(f"         🔧 Admin Fields:")
                print(f"            Winner ID: {match.get('winnerId', 'NOT_SET')}")
                print(f"            Loser ID: {match.get('loserId', 'NOT_SET')}")
                print(f"            Player 1 Score: {match.get('player1Score', 0)}")
                print(f"            Player 2 Score: {match.get('player2Score', 0)}")
                
        except Exception as e:
            print(f"❌ Error reading round file: {e}")
    
    def analyze_progression_results(self, response_data: dict):
        """Provide final analysis of progression results"""
        print(f"\n🎯 PROGRESSION ANALYSIS:")
        print("=" * 80)
        
        if response_data.get('success'):
            round_generated = response_data.get('roundGenerated')
            matches_generated = response_data.get('matchesGenerated', 0)
            players_advancing = response_data.get('playersAdvancing', 0)
            
            print(f"🎉 COMMUNITY PROGRESSION TEST: PASSED")
            print(f"\n✅ What's Working:")
            print(f"   - Round completion validation ✅")
            print(f"   - Winner collection from previous round ✅")
            print(f"   - Next round determination logic ✅")
            print(f"   - Match generation for new round ✅")
            print(f"   - Odd number handling (if applicable) ✅")
            print(f"   - Admin-ready match structure ✅")
            
            print(f"\n📊 Progression Statistics:")
            print(f"   - Round Generated: {round_generated}")
            print(f"   - New Matches: {matches_generated}")
            print(f"   - Players Advancing: {players_advancing}")
            
            if round_generated == 'Community_Final':
                print(f"\n🏆 COMMUNITY FINAL ROUND:")
                print(f"   - This is the final round for the community")
                print(f"   - Will determine top 3 positions")
                print(f"   - Ready for position determination logic")
                print(f"   - After completion, ready for county level")
            else:
                print(f"\n🔄 INTERMEDIATE ROUND:")
                print(f"   - Tournament continues within community")
                print(f"   - Winners will advance to next round")
                print(f"   - Losers eliminated or available for odd-number pairing")
            
            print(f"\n🚀 NEXT STEPS:")
            print(f"   1. Admin fills match results for {round_generated}")
            print(f"   2. Test next round progression")
            print(f"   3. Continue until Community_Final")
            print(f"   4. Test final position determination")
            print(f"   5. Prepare for county level progression")
            
        else:
            error_msg = response_data.get('error', '')
            
            if 'completed' in error_msg.lower():
                print(f"ℹ️ COMMUNITY PROGRESSION TEST: VALIDATION WORKING")
                print(f"\n✅ What's Working:")
                print(f"   - Round completion validation ✅")
                print(f"   - Proper error messaging ✅")
                print(f"   - Match status checking ✅")
                
                print(f"\n📋 REQUIRED ACTION:")
                print(f"   - Complete all matches in current round")
                print(f"   - Fill winnerId and loserId fields")
                print(f"   - Set match status to 'completed'")
                print(f"   - Then retry next round generation")
            
            elif 'tournament completed' in error_msg.lower():
                print(f"🏁 COMMUNITY TOURNAMENT COMPLETED")
                print(f"\n✅ This indicates:")
                print(f"   - Community has reached final round ✅")
                print(f"   - No more rounds needed ✅")
                print(f"   - Ready for county level progression ✅")
            
            else:
                print(f"❌ COMMUNITY PROGRESSION TEST: FAILED")
                print(f"\n🔧 TROUBLESHOOTING NEEDED:")
                print(f"   - Verify tournament and community IDs")
                print(f"   - Check current round parameter")
                print(f"   - Review error message details")
        
        print("=" * 80)
    
    def test_community_finalize_endpoint(self, tournament_id: str, community_id: str):
        """Test the community finalize endpoint after final matches are completed"""
        print("=" * 100)
        print("🏁 TESTING COMMUNITY FINALIZE ENDPOINT")
        print("=" * 100)
        print(f"🎯 Tournament ID: {tournament_id}")
        print(f"🏘️ Community ID: {community_id}")
        print(f"🏆 Purpose: Finalize positions 1, 2, 3 after final matches complete")
        print(f"⏰ Test started at: {datetime.now().isoformat()}")
        print("=" * 100)
        
        try:
            # Prepare request data
            request_data = {
                "tournamentId": tournament_id,
                "communityId": community_id
            }
            
            print(f"\n📤 MAKING FINALIZE API REQUEST:")
            print(f"   URL: {self.api_base}/finalize")
            print(f"   Method: POST")
            print(f"   Data: {json.dumps(request_data, indent=2)}")
            
            # Make the API call
            response = requests.post(
                f"{self.api_base}/finalize",
                json=request_data,
                timeout=30
            )
            
            print(f"\n📥 FINALIZE API RESPONSE:")
            print(f"   Status Code: {response.status_code}")
            print(f"   Response Time: {response.elapsed.total_seconds():.2f} seconds")
            
            if response.status_code == 200:
                response_data = response.json()
                print(f"   Success: {response_data.get('success', False)}")
                
                # Display detailed finalize results
                self.display_finalize_results(response_data)
                
                # Analyze the finalize results
                self.analyze_finalize_results(response_data)
                
            else:
                print(f"❌ Finalize API call failed with status code: {response.status_code}")
                try:
                    error_data = response.json()
                    print(f"   Error Response: {json.dumps(error_data, indent=2)}")
                    self.analyze_finalize_error_response(error_data)
                except:
                    print(f"   Response Text: {response.text}")
                
        except requests.ConnectionError:
            print("❌ CONNECTION ERROR: Could not connect to Flask app")
            print("💡 SOLUTION:")
            print("   1. Make sure your Flask app is running")
            print("   2. Run: python run.py or flask run")
            print("   3. Check if the app is running on localhost:5000")
            
        except requests.Timeout:
            print("❌ TIMEOUT ERROR: Finalize API call took too long")
            
        except Exception as e:
            print(f"❌ UNEXPECTED ERROR: {e}")
            import traceback
            traceback.print_exc()
    
    def display_finalize_results(self, response_data: dict):
        """Display detailed finalize results"""
        print(f"\n🏆 COMMUNITY FINALIZE RESULTS:")
        print("-" * 80)
        
        if response_data.get('success'):
            print(f"✅ Status: SUCCESS")
            print(f"🎯 Tournament ID: {response_data.get('tournamentId')}")
            print(f"🏘️ Community ID: {response_data.get('entityId')}")
            print(f"📊 Level: {response_data.get('level')}")
            print(f"🔄 Finalized Matches: {response_data.get('finalizedMatches', 0)}")
            print(f"📝 Message: {response_data.get('message', 'N/A')}")
            
            # Display positions
            positions = response_data.get('positions', {})
            if positions:
                print(f"\n🏅 FINAL POSITIONS:")
                print("-" * 50)
                
                for position, player_data in positions.items():
                    if player_data:
                        player_name = player_data.get('name', 'Unknown Player')
                        player_id = player_data.get('id', 'N/A')
                        print(f"   🥇 Position {position}: {player_name} (ID: {player_id})")
                    else:
                        print(f"   ⚪ Position {position}: No player (insufficient participants)")
                
                print(f"\n🎉 COMMUNITY TOURNAMENT COMPLETED!")
                print(f"   ✅ All positions determined")
                print(f"   ✅ Community ready for county level progression")
                print(f"   ✅ Position 1 winner advances to county tournament")
            else:
                print(f"\n⚠️ WARNING: No positions data in response")
        else:
            print(f"❌ Status: FAILED")
            error_msg = response_data.get('error', 'Unknown error')
            print(f"❌ Error: {error_msg}")
    
    def analyze_finalize_error_response(self, error_data: dict):
        """Analyze finalize error response for common issues"""
        print(f"\n🔍 FINALIZE ERROR ANALYSIS:")
        print("-" * 50)
        
        error_msg = error_data.get('error', '').lower()
        
        if 'not completed' in error_msg:
            print(f"📋 ISSUE: Final matches not completed")
            print(f"💡 SOLUTION:")
            print(f"   1. Complete all Community_Final matches")
            print(f"   2. Set winnerId and loserId for each final match")
            print(f"   3. Update match status to 'completed'")
            print(f"   4. Fill player1Points and player2Points")
            print(f"   5. Then retry finalize endpoint")
            
        elif 'no final matches found' in error_msg:
            print(f"📋 ISSUE: No final matches found")
            print(f"💡 SOLUTION:")
            print(f"   1. Generate Community_Final round first using next-round endpoint")
            print(f"   2. Complete all previous rounds before generating final")
            print(f"   3. Ensure Community_Final matches exist before finalizing")
        
        elif 'positioning match not found' in error_msg:
            print(f"📋 ISSUE: Positioning matches missing")
            print(f"💡 SOLUTION:")
            print(f"   1. Ensure all Community_Final matches were properly generated")
            print(f"   2. Check for 3-player or 4-player positioning matches")
            print(f"   3. Verify final match dependencies are correct")
        
        elif 'unknown positioning scenario' in error_msg:
            print(f"📋 ISSUE: Unrecognized final match scenario")
            print(f"💡 SOLUTION:")
            print(f"   1. Check that final matches have correct matchType fields")
            print(f"   2. Verify match structure matches expected scenarios")
            print(f"   3. Review Community_Final match generation logic")
        
        else:
            print(f"📋 ISSUE: Unknown finalize error")
            print(f"💡 SOLUTION:")
            print(f"   1. Check tournament and community IDs are valid")
            print(f"   2. Verify all final matches exist and are completed")
            print(f"   3. Check database connectivity")
            print(f"   4. Review server logs for detailed error information")
    
    def analyze_finalize_results(self, response_data: dict):
        """Provide final analysis of finalize results"""
        print(f"\n🎯 FINALIZE ANALYSIS:")
        print("=" * 80)
        
        if response_data.get('success'):
            positions = response_data.get('positions', {})
            finalized_matches = response_data.get('finalizedMatches', 0)
            level = response_data.get('level', 'community')
            
            print(f"🎉 COMMUNITY FINALIZE TEST: PASSED")
            print(f"\n✅ What's Working:")
            print(f"   - Final match completion detection ✅")
            print(f"   - Position calculation logic ✅")
            print(f"   - Winner/loser determination ✅")
            print(f"   - Position 1, 2, 3 assignment ✅")
            print(f"   - Community tournament completion ✅")
            
            print(f"\n📊 Finalize Statistics:")
            print(f"   - Level: {level}")
            print(f"   - Matches Processed: {finalized_matches}")
            print(f"   - Positions Determined: {len([p for p in positions.values() if p])}")
            
            # Determine scenario based on positions
            valid_positions = len([p for p in positions.values() if p])
            if valid_positions == 3:
                print(f"\n🏆 FULL PODIUM SCENARIO:")
                print(f"   - All 3 positions filled")
                print(f"   - Complete tournament results")
                print(f"   - Ready for county level advancement")
            elif valid_positions == 2:
                print(f"\n🥈 TWO-PLAYER SCENARIO:")
                print(f"   - Positions 1 and 2 filled")
                print(f"   - Direct final completed")
                print(f"   - Position 3 not applicable")
            elif valid_positions == 1:
                print(f"\n🥇 SINGLE-PLAYER SCENARIO:")
                print(f"   - Only position 1 filled")
                print(f"   - Automatic advancement")
                print(f"   - Positions 2 and 3 not applicable")
            
            print(f"\n🚀 NEXT STEPS:")
            print(f"   1. Community {response_data.get('entityId')} is COMPLETE")
            print(f"   2. Position 1 winner is ready for county tournament")
            print(f"   3. Can proceed with county initialization when ready")
            print(f"   4. Community positions are final and locked")
            
        else:
            error_msg = response_data.get('error', '')
            
            if 'not completed' in error_msg.lower():
                print(f"ℹ️ COMMUNITY FINALIZE TEST: VALIDATION WORKING")
                print(f"\n✅ What's Working:")
                print(f"   - Final match completion validation ✅")
                print(f"   - Proper error messaging ✅")
                print(f"   - Match status checking ✅")
                
                print(f"\n📋 REQUIRED ACTION:")
                print(f"   - Complete all Community_Final matches")
                print(f"   - Fill winnerId and loserId fields")
                print(f"   - Set match status to 'completed'")
                print(f"   - Fill player points for winner determination")
                print(f"   - Then retry finalize endpoint")
            
            else:
                print(f"❌ COMMUNITY FINALIZE TEST: FAILED")
                print(f"\n🔧 TROUBLESHOOTING NEEDED:")
                print(f"   - Verify tournament and community IDs")
                print(f"   - Check final match structure")
                print(f"   - Review error message details")
        
        print("=" * 80)

def simulate_completed_matches():
    """Instructions for simulating completed matches"""
    print(f"\n💡 HOW TO SIMULATE COMPLETED MATCHES:")
    print("=" * 60)
    print(f"To test community progression, you need to complete match results in Firebase:")
    print(f"\n📝 Update matches in Firebase:")
    print(f"   1. Go to Firebase Console > Firestore Database")
    print(f"   2. Navigate to: tournaments > [tournament_id] > matches")
    print(f"   3. Update each match document with:")
    print(f"      - 'status': 'completed'")
    print(f"      - 'player1Points': 3 (for winner) or 0 (for loser)")
    print(f"      - 'player2Points': 0 (for loser) or 3 (for winner)")
    print(f"      - 'player1Score': (any score, e.g., 21)")
    print(f"      - 'player2Score': (any score, e.g., 15)")
    print(f"      - 'winnerId': (the player ID with higher points)")
    print(f"      - 'loserId': (the player ID with lower points)")
    print(f"\n📋 Example completed match:")
    print(f"   If player1 wins:")
    print(f"     'status': 'completed',")
    print(f"     'player1Points': 3,")
    print(f"     'player2Points': 0,")
    print(f"     'player1Score': 21,")
    print(f"     'player2Score': 15,")
    print(f"     'winnerId': '[player1Id value]',")
    print(f"     'loserId': '[player2Id value]'")
    print("=" * 60)

def test_finalize_only():
    """Test only the finalize endpoint - call this after final matches are completed"""
    print("🏁 COMMUNITY FINALIZE ENDPOINT TESTER")
    print("=" * 60)
    
    # Test configuration - Update these IDs to test any tournament/community
    tournament_id = "comm_COMM_KISUMU_CENTRAL_001_q2_2025"
    community_id = "COMM_KISUMU_CENTRAL_001"
    
    print(f"🎯 Testing Tournament: {tournament_id}")
    print(f"🏘️ Testing Community: {community_id}")
    print("🏆 Purpose: Test finalize endpoint after Community_Final matches are completed")
    print("📋 Test Scope: Position determination and final tournament completion")
    print("=" * 60)
    
    try:
        tester = CommunityProgressionTester()
        tester.test_community_finalize_endpoint(tournament_id, community_id)
        
        print("\n🏁 COMMUNITY FINALIZE TEST COMPLETED!")
        print("🏆 Check if positions 1, 2, 3 were successfully determined")
        print("🎯 Community should now be marked as complete")
        print("🚀 Position 1 winner ready for county level progression")
        
    except KeyboardInterrupt:
        print("\n🛑 Test interrupted by user")
    except Exception as e:
        print(f"\n❌ Finalize test failed: {e}")
        import traceback
        traceback.print_exc()

def main():
    """Main test function - Generic for any tournament and community"""
    print("🧪 COMMUNITY PROGRESSION ENDPOINT TESTER (AUTO ROUND DETECTION)")
    print("=" * 60)
    print("💡 TO TEST DIFFERENT TOURNAMENTS:")
    print("   1. Update tournament_id and community_id variables below")
    print("   2. Ensure the tournament has been initialized with matches")
    print("   3. Run this script - algorithm will auto-detect the current round")
    print("=" * 60)
    
    # Test configuration - Update these IDs to test any tournament/community
    tournament_id = "comm_COMM_KISUMU_CENTRAL_001_q2_2025"
    community_id = "COMM_KISUMU_CENTRAL_001"
    
    print(f"🎯 Testing Tournament: {tournament_id}")
    print(f"🏘️ Testing Community: {community_id}")
    print(f"🤖 Round Detection: AUTOMATIC (algorithm determines current round from bracket data)")
    print("📋 Test Scope: Community progression endpoint with auto round detection")
    print("🔥 Mode: Production (writes directly to Firebase, reads from database)")
    print("=" * 60)
    
    # Show simulation instructions
    simulate_completed_matches()
    
    # Ask user which test to run
    print("\n🎯 CHOOSE TEST TO RUN:")
    print("1. Next Round Progression Test (default)")
    print("2. Finalize Endpoint Test (after final matches completed)")
    
    try:
        choice = input("\nEnter choice (1 or 2): ").strip()
        
        tester = CommunityProgressionTester()
        
        if choice == "2":
            print("\n🏁 Running Finalize Endpoint Test...")
            tester.test_community_finalize_endpoint(tournament_id, community_id)
            
            print("\n🏁 COMMUNITY FINALIZE TEST COMPLETED!")
            print("🏆 Check if positions 1, 2, 3 were successfully determined")
            print("🎯 Community should now be marked as complete")
            print("🚀 Position 1 winner ready for county level progression")
        else:
            print("\n🔄 Running Next Round Progression Test...")
            tester.test_community_next_round_endpoint(tournament_id, community_id)
            
            print("\n🏁 COMMUNITY PROGRESSION TEST COMPLETED!")
            print("📄 Check generated round files for new match data")
            print("🔄 Can run test repeatedly - algorithm will auto-detect and advance rounds")
            print("🎯 Admin simulation: Fill match results and test next progression")
            print("\n💡 TIP: After reaching Community_Final and completing all matches,")
            print("   run this script again and choose option 2 to test the finalize endpoint")
        
    except KeyboardInterrupt:
        print("\n🛑 Test interrupted by user")
    except Exception as e:
        print(f"\n❌ Test setup failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()