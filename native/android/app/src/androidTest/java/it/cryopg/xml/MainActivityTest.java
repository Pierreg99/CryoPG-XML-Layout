package it.cryopg.xml;
import androidx.test.ext.junit.rules.ActivityScenarioRule;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import org.junit.Rule;
import org.junit.Test;
import org.junit.runner.RunWith;
import static androidx.test.espresso.Espresso.onView;
import static androidx.test.espresso.action.ViewActions.click;
import static androidx.test.espresso.assertion.ViewAssertions.matches;
import static androidx.test.espresso.matcher.ViewMatchers.withId;
import static androidx.test.espresso.matcher.ViewMatchers.withText;
@RunWith(AndroidJUnit4.class)
public class MainActivityTest {
    @Rule public ActivityScenarioRule<MainActivity> rule = new ActivityScenarioRule<>(MainActivity.class);
    @Test public void accessibleLaunchTarget() {
        rule.getScenario().onActivity(activity -> {
            android.view.View button = activity.findViewById(R.id.launch);
            android.widget.TextView label = (android.widget.TextView) button;
            org.junit.Assert.assertTrue(button.isFocusable());
            org.junit.Assert.assertTrue(button.isClickable());
            org.junit.Assert.assertFalse(label.getText().toString().trim().isEmpty());
            float density = activity.getResources().getDisplayMetrics().density;
            org.junit.Assert.assertTrue(button.getMeasuredHeight() >= Math.round(48 * density));
        });
    }
    @Test public void clickUpdatesTitle() {
        onView(withId(R.id.launch)).perform(click());
        onView(withId(R.id.title)).check(matches(withText(R.string.ready)));
    }
}
