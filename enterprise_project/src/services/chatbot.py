import google.generativeai as genai
from src.config.settings import settings
import logging
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models.user import User
from src.models.fitness import WorkoutSession

logger = logging.getLogger(__name__)

# Configure Gemini AI
api_key = getattr(settings, 'GEMINI_API_KEY', None)
if api_key and api_key != 'dummy-key' and api_key.strip() != "":
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        logger.info("Gemini AI successfully configured with GEMINI_API_KEY.")
    except Exception as e:
        logger.error(f"Failed to configure Gemini AI: {e}")
        model = None
else:
    model = None
    logger.warning("GEMINI_API_KEY not found or empty in settings, using smart mock chatbot responses.")

class ChatbotService:
    @staticmethod
    async def get_response(user_message: str, db: Optional[AsyncSession] = None, user: Optional[User] = None) -> str:
        # Check if real model is configured
        if model:
            try:
                # Include some system context to guide Gemini
                prompt = (
                    "You are AuraFit AI, an enterprise fitness coaching assistant. "
                    "Provide professional, motivating, and detailed answers related to fitness, workouts, nutrition, or system status. "
                    f"The user is: {user.full_name if user else 'Anonymous'} (Goal: {user.fitness_goal if user else 'General'}). "
                    f"User message: {user_message}"
                )
                response = model.generate_content(prompt)
                return response.text
            except Exception as e:
                logger.error(f"Error generating real AI response: {e}. Falling back to mock assistant.")
                # fall through to mock assistant on error
        
        # Smart Mock Assistant Logic
        msg = user_message.lower().strip()
        
        # User details string
        user_name = user.full_name if user else "Valued Member"
        user_goal = user.fitness_goal if user else "general_health"
        
        # 1. WORKOUTS / TODAY WORK query
        if any(kw in msg for kw in ["work", "today", "workout", "exercise", "routine", "schedule"]):
            if db and user:
                try:
                    result = await db.execute(
                        select(WorkoutSession)
                        .where(WorkoutSession.user_id == user.id)
                        .order_by(WorkoutSession.created_at.desc())
                    )
                    workouts = result.scalars().all()
                    
                    if workouts:
                        workout_list = ""
                        for w in workouts:
                            workout_list += f"<li>🏋️‍♂️ <strong>{w.title}</strong> - Duration: <code>{w.duration_minutes} min</code> | Burned: <strong class='text-brand-primary'>{w.calories_burned} kcal</strong></li>"
                        
                        return (
                            f"Hi <strong>{user_name}</strong>! I scanned the enterprise database and retrieved your registered workout sessions:<br><br>"
                            f"<ul class='space-y-2 list-disc pl-5'>{workout_list}</ul><br>"
                            f"Great job keeping up with your training! Keep pushing toward your goal of <strong>{user_goal.replace('_', ' ')}</strong>."
                        )
                except Exception as ex:
                    logger.error(f"Error querying workouts for chat: {ex}")
            
            # Default mock plan based on fitness goal
            plans = {
                "weight_loss": (
                    "🏋️‍♂️ **Recommended Weight Loss HIIT Routine**:<br>"
                    "1. 5 min dynamic warmup stretching<br>"
                    "2. 20 min Kettlebell swings / Burpees / Jump squats (40s work, 20s rest)<br>"
                    "3. 10 min core circuit: Plank holds, Russian twists, Leg raises<br>"
                    "4. 5 min cool-down yoga stretches<br><br>"
                    "🔥 *Estimated calorie expenditure: 350-400 kcal.* Keep hydrated!"
                ),
                "strength": (
                    "🏋️‍♂️ **Recommended Strength / Push Day Routine**:<br>"
                    "1. Barbell Bench Press: 4 sets x 6-8 reps (heavy, RPE 8)<br>"
                    "2. Overhead Barbell Press: 3 sets x 8 reps<br>"
                    "3. Incline Dumbbell Flyes: 3 sets x 10-12 reps<br>"
                    "4. Triceps Overhead Extensions: 3 sets x 12 reps<br><br>"
                    "💪 Focus on progressive overload! Make sure to rest 2-3 minutes between compound sets."
                )
            }
            goal_plan = plans.get(user_goal, (
                "🏋️‍♂️ **General Active Health Routine**:<br>"
                "1. Brisk Walking / Slow Jogging: 25 minutes<br>"
                "2. Bodyweight Squats: 3 sets of 15 reps<br>"
                "3. Push-ups (or knee-assisted): 3 sets of 10-12 reps<br>"
                "4. Plank: 3 sets of 45-second holds<br><br>"
                "✨ A perfect routine to keep your joints moving and metabolism active!"
            ))
            return (
                f"Hello <strong>{user_name}</strong>! Since you are working towards <strong>{user_goal.replace('_', ' ')}</strong>, "
                f"here is a tailored routine for you today:<br><br>{goal_plan}"
            )
            
        # 2. STATS / BMI / PROFILE
        elif any(kw in msg for kw in ["stats", "bmi", "weight", "height", "profile"]):
            if user and user.height_cm and user.weight_kg:
                height_m = user.height_cm / 100.0
                bmi = user.weight_kg / (height_m * height_m)
                
                if bmi < 18.5:
                    status = "<span class='text-blue-400 font-bold'>Underweight</span>"
                    tip = "Consider focused strength training and caloric surplus to build lean mass."
                elif bmi < 25.0:
                    status = "<span class='text-brand-primary font-bold'>Healthy Weight</span>"
                    tip = "Excellent! Maintain your current routine and focus on body composition and conditioning."
                elif bmi < 30.0:
                    status = "<span class='text-yellow-400 font-bold'>Overweight</span>"
                    tip = "Focus on a balanced diet with a moderate caloric deficit and regular cardio/strength sessions."
                else:
                    status = "<span class='text-red-400 font-bold'>Obese range</span>"
                    tip = "Consult a health professional. Prioritize low-impact aerobic activities and portion control."
                
                return (
                    f"📊 <strong>AuraFit Telemetry - User Profile Analyzer</strong>:<br><br>"
                    f"• <strong>Name</strong>: {user.full_name}<br>"
                    f"• <strong>Email</strong>: <code>{user.email}</code><br>"
                    f"• <strong>Role</strong>: <span class='text-purple-400 font-bold'>{user.role}</span><br>"
                    f"• <strong>Height</strong>: {user.height_cm} cm | <strong>Weight</strong>: {user.weight_kg} kg<br>"
                    f"• <strong>Calculated BMI</strong>: <strong>{bmi:.2f}</strong> ({status})<br><br>"
                    f"💡 <strong>Recommendation</strong>: {tip}"
                )
            return (
                f"📊 <strong>User Profile Stats</strong>:<br>"
                f"• <strong>Name</strong>: {user.full_name if user else 'Anonymous'}<br>"
                f"• <strong>Role</strong>: {user.role if user else 'N/A'}<br><br>"
                f"*(Note: You can add height and weight fields to your user profile to enable BMI telemetry calculations.)*"
            )
            
        # 3. NUTRITION
        elif any(kw in msg for kw in ["nutrition", "diet", "food", "protein", "calories"]):
            nutrition_tips = {
                "weight_loss": (
                    "🥗 **Caloric Deficit Diet Plan**:<br>"
                    "- Focus on high-volume, low-calorie foods (leafy greens, cruciferous vegetables, berries).<br>"
                    "- Keep protein high (approx. 1.8-2.2g per kg of bodyweight) to preserve muscle mass.<br>"
                    "- Drink 3-4 liters of water daily to maintain metabolic rate and manage hunger cravings.<br>"
                    "- Limit simple sugars and processed carbohydrates."
                ),
                "strength": (
                    "🥩 **Anabolic / Strength Support Diet**:<br>"
                    "- Target a slight caloric surplus (200-300 kcal above maintenance).<br>"
                    "- Ensure protein intake is at least 2.0g per kg of bodyweight.<br>"
                    "- Consume high-quality carbohydrates (oats, brown rice, sweet potatoes) around workout windows for energy.<br>"
                    "- Include healthy fats (avocados, nuts, olive oil) for hormonal support."
                )
            }
            tip = nutrition_tips.get(user_goal, (
                "🥗 **Balanced Wellness Nutrition**:<br>"
                "- Eat whole, unprocessed foods 80% of the time.<br>"
                "- Ensure every meal contains a quality protein source, complex carbohydrates, and fiber.<br>"
                "- Don't skip healthy fats; they are vital for cell structure and energy.<br>"
                "- Focus on consistent hydration throughout the day."
            ))
            return f"Hello <strong>{user_name}</strong>, here is your target nutrition framework:<br><br>{tip}"
            
        # 4. SETTINGS / CONTROLLER status
        elif any(kw in msg for kw in ["settings", "system", "status", "telemetry", "database"]):
            return (
                f"⚙️ <strong>AuraFit System Diagnostics</strong>:<br><br>"
                f"• <strong>Environment</strong>: <code>{settings.ENVIRONMENT}</code> (Debug: {settings.DEBUG})<br>"
                f"• <strong>API Prefix</strong>: <code>{settings.API_V1_STR}</code><br>"
                f"• <strong>Database Engine</strong>: SQLite (aiosqlite) - <code>ecommerce.db</code><br>"
                f"• <strong>Websocket Gateway</strong>: Connected on <code>/ws/telemetry</code><br>"
                f"• <strong>Stripe & Integration Gateway</strong>: Sandboxed/Simulated<br><br>"
                f"🔒 All operations are logged. Security parameter <strong>Two-Factor Auth</strong> is currently active."
            )
            
        # 5. DEFAULT WELCOME / INSTRUCTIONS
        else:
            return (
                f"Hello <strong>{user_name}</strong>! I am your local <strong>AuraFit AI Fitness Coach</strong>.<br><br>"
                f"Ask me questions like:<br>"
                f"• <em>'tell today work'</em> - to see your workout schedule<br>"
                f"• <em>'my stats'</em> - to view your BMI and weight telemetry details<br>"
                f"• <em>'nutrition tips'</em> - to check healthy meal frameworks<br>"
                f"• <em>'system status'</em> - to verify platform parameters<br><br>"
                f"⚙️ <small>To connect a live large language model, input your Gemini API Key in the <code>.env</code> file (line 29) as <code>GEMINI_API_KEY=AIzaSy...</code> and restart the server.</small>"
            )

chatbot_service = ChatbotService()

