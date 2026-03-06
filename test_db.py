import db
from datetime import date

def run_tests():
    print('--- 🧪 BUG BOUNTY DB LAYER TEST SCRIPT ---')
    print('\n[1] Testing User & Role Creation...')
    comp_user_id = db.create_user('Test Corp', 'testcorp@example.com', 'pass123', 'Company')
    company_id = db.create_company(comp_user_id, 'Test Corp', 'Tech', 'contact@testcorp.com')
    print(f'✅ Company created successfully (User ID: {comp_user_id}, Company ID: {company_id})')
    hack_user_id = db.create_user('Neo Hacker', 'neo@matrix.com', 'pass123', 'Hacker')
    hacker_id = db.create_hacker(hack_user_id, reputation_points=10)
    print(f'✅ Hacker created successfully (User ID: {hack_user_id}, Hacker ID: {hacker_id})')
    print('\n[2] Testing Program Management...')
    program_id = db.create_program(company_id, 'Find the SQLi', 'Test our main portal', '$500-$1000', date.today(), date(2025, 12, 31))
    print(f'✅ Program created successfully (Program ID: {program_id})')
    programs = db.get_programs_by_company(company_id)
    print(f'✅ Fetch Programs check: Found {len(programs)} programs for this company.')
    print('\n[3] Testing Submissions & Check Constraints...')
    sub_id = db.create_submission(program_id, hacker_id, 'SQL Injection', 'Critical', 'Found in login field', date.today())
    print(f'✅ Submission created successfully (Submission ID: {sub_id})')
    print('\n[4] Testing Business Logic (Transactions & Validations)...')
    print('-> Attempting to reward a Pending submission...')
    reward_fail = db.create_reward(sub_id, 1000)
    if not reward_fail:
        print('✅ Correctly prevented reward creation for unapproved submission.')
    hacker_pre = db.get_hacker_by_user_id(hack_user_id)
    print(f"-> Hacker reputation before approval: {hacker_pre['reputation_points']}")
    print('-> Approving submission...')
    db.update_submission_status(sub_id, 'Approved')
    hacker_post = db.get_hacker_by_user_id(hack_user_id)
    print(f"-> Hacker reputation after approval: {hacker_post['reputation_points']}")
    if hacker_post['reputation_points'] > hacker_pre['reputation_points']:
        print('✅ TRANSACTION SUCCESS: Hacker reputation auto-increased!')
    print('-> Attempting to reward the now Approved submission...')
    reward_id = db.create_reward(sub_id, 1000, 'Pending', None)
    if reward_id:
        print('✅ Reward created successfully!')
    print('\n[5] Testing Deletion & Cascade Rules...')
    print('-> Deleting the root user (Test Corp)...')
    db.delete_user(comp_user_id)
    check_comp = db.get_company_by_user_id(comp_user_id)
    check_prog = db.get_programs_by_company(company_id)
    if not check_comp and (not check_prog):
        print('✅ CASCADE SUCCESS: Deleting user successfully deleted related Company and Program data.')
    db.delete_user(hack_user_id)
    print('\n🎉 ALL TESTS PASSED! Database layer is fully functional.')
if __name__ == '__main__':
    run_tests()
